"""
AWS Glue ETL Job: Convert PI tag CSVs to partitioned Parquet.

Reads CSVs from S3, enriches with tag metadata from tags.db,
assigns equipment groups, and writes month+equip_group partitioned Parquet.

Upload tags.db to s3://YOUR-BUCKET/config/tags.db before running.

Job parameters (set in Glue console or CLI):
  --SOURCE_PATH   s3://YOUR-BUCKET/raw-csv/
  --OUTPUT_PATH   s3://YOUR-BUCKET/parquet/
  --DB_PATH       s3://YOUR-BUCKET/config/tags.db
"""

import sys
import sqlite3
import boto3
import tempfile
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import StringType
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ["JOB_NAME", "SOURCE_PATH", "OUTPUT_PATH", "DB_PATH"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# --- Load tag metadata from tags.db ---
# Download SQLite DB from S3 to local temp file (Glue workers have local disk)
s3 = boto3.client("s3")
db_parts = args["DB_PATH"].replace("s3://", "").split("/", 1)
db_bucket, db_key = db_parts[0], db_parts[1]

local_db = tempfile.mktemp(suffix=".db")
s3.download_file(db_bucket, db_key, local_db)

con = sqlite3.connect(local_db)
rows = con.execute(
    "SELECT tag_name, short_tag, equipment_id, equip_type, plant_area, "
    "device, signal_type, unit_hint FROM tags"
).fetchall()
cols = ["tag_name", "short_tag", "equipment_id", "equip_type", "plant_area",
        "device", "signal_type", "unit_hint"]
con.close()

tag_df = spark.createDataFrame(rows, cols)

# --- Equipment group mapping ---
EQUIP_GROUP_RULES = {
    "C": {
        "SC": "CPP-Sizing", "SU": "CPP-Sizing", "SB": "CPP-Sizing",
        "SL": "CPP-Sizing", "FE": "CPP-Sizing",
        "FC": "CPP-Flotation", "FI": "CPP-Flotation", "FA": "CPP-Flotation",
        "CE": "CPP-Dewatering", "VP": "CPP-Dewatering", "FP": "CPP-Dewatering",
        "TH": "CPP-Dewatering", "TK": "CPP-Dewatering",
        "PU": "CPP-Pumps",
        "APC": "CPP-APC",
    }
}
AREA_MAP = {"R": "ROM", "P": "Product"}

@F.udf(StringType())
def assign_equip_group(plant_area, equip_type):
    if plant_area in AREA_MAP:
        return AREA_MAP[plant_area]
    if plant_area == "C":
        return EQUIP_GROUP_RULES["C"].get(equip_type, "CPP-Other")
    return "Misc"

tag_df = tag_df.withColumn("equip_group", assign_equip_group("plant_area", "equip_type"))

# --- Read all CSVs ---
raw = spark.read.option("header", True).csv(args["SOURCE_PATH"])
# CSVs have columns: PIPoint, Timestamp, Value
raw = raw.withColumnRenamed("PIPoint", "tag_name") \
         .withColumnRenamed("Timestamp", "timestamp_str") \
         .withColumnRenamed("Value", "value")

# Parse timestamp (dd/MM/yyyy h:mm:ss a)
raw = raw.withColumn("timestamp", F.to_timestamp("timestamp_str", "dd/MM/yyyy h:mm:ss a")) \
         .drop("timestamp_str")

# --- Join with tag metadata ---
enriched = raw.join(tag_df, on="tag_name", how="inner")

# Add month partition column
enriched = enriched.withColumn("month", F.date_format("timestamp", "yyyy-MM"))

# --- Write partitioned Parquet ---
enriched.select(
    "timestamp", "tag_name", "short_tag", "value",
    "equipment_id", "equip_type", "device", "signal_type", "unit_hint",
    "month", "equip_group"
).repartition("month", "equip_group") \
 .write.mode("overwrite") \
 .partitionBy("month", "equip_group") \
 .parquet(args["OUTPUT_PATH"])

job.commit()
