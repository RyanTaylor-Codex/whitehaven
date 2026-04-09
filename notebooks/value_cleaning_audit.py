#!/usr/bin/env python
# coding: utf-8
# agemaker-user@default:~/pipelines$ nohup python -u iot_cleaning.py > output.log 2>&1 &
# [2] 14681

# In[4]:


import json
import boto3
import pandas as pd
from io import BytesIO, StringIO
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from time import time

BUCKET = "ampla-iqt-blackwater-data-dev-486152588687"
CSV_PREFIX = "data/bronze/pi-tags" 
AUDIT_PREFIX = "data/bronze" 
WORKERS = 50 

s3 = boto3.client("s3")

BOOL_MAP = {
    "true": 1.0, "false": 0.0,
    "on": 1.0, "off": 0.0,
    "running": 1.0, "stopped": 0.0,
    "open": 1.0, "closed": 0.0,
    "active": 1.0, "inactive": 0.0,
    "auto": 1.0, "manual": 0.0,
    "enabled": 1.0, "disabled": 0.0,
}


# In[5]:


# List all CSVs
paginator = s3.get_paginator("list_objects_v2")
csv_keys = []
for page in paginator.paginate(Bucket=BUCKET, Prefix=CSV_PREFIX):
    for obj in page.get("Contents", []):
        if obj["Key"].endswith(".csv"):
            csv_keys.append(obj["Key"])

print(f"Found {len(csv_keys)} CSV files")


# In[6]:


def scan_csv(key):
    """Scan one CSV and return classification counts."""
    try:
        obj = s3.get_object(Bucket=BUCKET, Key=key)
        df = pd.read_csv(BytesIO(obj["Body"].read()), usecols=["Value"])
        vals = df["Value"]
        n = len(vals)

        null_n = int(vals.isna().sum())
        numeric = pd.to_numeric(vals, errors="coerce")
        num_n = int((numeric.notna() & vals.notna()).sum())

        remaining = vals[numeric.isna() & vals.notna()].str.strip().str.lower()
        bool_n = int(remaining.isin(BOOL_MAP).sum())

        unmapped = remaining[~remaining.isin(BOOL_MAP)]
        unmapped_dict = unmapped.value_counts().to_dict() if len(unmapped) > 0 else {}

        return {
            "file": key.split("/")[-1],
            "total": n, "numeric": num_n, "boolean": bool_n,
            "null": null_n, "unmapped": len(unmapped),
            "unmapped_values": unmapped_dict,
        }
    except Exception as e:
        return {"file": key.split("/")[-1], "total": 0, "numeric": 0,
                "boolean": 0, "null": 0, "unmapped": 0,
                "unmapped_values": {}, "error": str(e)}


# In[ ]:


# Scan all CSVs with threading
results = []
done = 0
start = time()
print("Starting")
with ThreadPoolExecutor(max_workers=WORKERS) as pool:
    futures = {pool.submit(scan_csv, key): key for key in csv_keys}
    for f in as_completed(futures):
        results.append(f.result())
        done += 1
        if done % 200 == 0:
            elapsed = time() - start
            rate = done / elapsed
            remaining = (len(csv_keys) - done) / rate
            print(f"  {done}/{len(csv_keys)} scanned... ({elapsed:.0f}s elapsed, ~{remaining:.0f}s remaining)")

elapsed = time() - start
print(f"\nDone scanning {len(results)} files in {elapsed:.0f}s.")


# In[ ]:


# Build report dataframe
report = pd.DataFrame(results)
report["numeric_pct"] = (report["numeric"] / report["total"] * 100).round(2)
report["boolean_pct"] = (report["boolean"] / report["total"] * 100).round(2)
report["unmapped_pct"] = (report["unmapped"] / report["total"] * 100).round(2)
report["unmapped_str"] = report["unmapped_values"].apply(
    lambda d: json.dumps(d, ensure_ascii=False) if d else ""
)

# Global unmapped summary
global_unmapped = Counter()
for d in report["unmapped_values"]:
    global_unmapped.update(d)

unmapped_df = pd.DataFrame(
    global_unmapped.most_common(),
    columns=["value", "count"],
)


# In[ ]:


# Print summary
t = report["total"].sum()
print(f"{'='*50}")
print(f"TOTAL ROWS:  {t:>12,}")
print(f"{'='*50}")
print(f"Numeric:     {report['numeric'].sum():>12,}  ({report['numeric'].sum()/t:>6.2%})")
print(f"Boolean:     {report['boolean'].sum():>12,}  ({report['boolean'].sum()/t:>6.2%})")
print(f"Null/empty:  {report['null'].sum():>12,}  ({report['null'].sum()/t:>6.2%})")
print(f"Unmapped:    {report['unmapped'].sum():>12,}  ({report['unmapped'].sum()/t:>6.2%})  ← become NaN")
print(f"{'='*50}")

if "error" in report.columns:
    errors = report[report["error"].notna()]
    if len(errors):
        print(f"\n⚠ {len(errors)} files had read errors")

print(f"\nUnmapped values ({len(unmapped_df)} distinct):")
print(unmapped_df.head(30).to_string(index=False))


# In[ ]:


# Show worst files with per-file breakdown
problem = report[report["unmapped"] > 0].sort_values("unmapped", ascending=False)
print(f"\nFiles with unmapped values ({len(problem)} files):\n")
for _, row in problem.head(30).iterrows():
    print(f"  {row['unmapped']:>8,} / {row['total']:>8,}  ({row['unmapped_pct']:>6.2f}%)  {row['file']}")
    for v, c in sorted(row["unmapped_values"].items(), key=lambda x: -x[1]):
        print(f"  {' ':>20} {c:>8,}× {repr(v)}")


# In[ ]:


# Save to S3
out_cols = ["file", "total", "numeric", "numeric_pct", "boolean", "boolean_pct",
            "null", "unmapped", "unmapped_pct", "unmapped_str"]
if "error" in report.columns:
    out_cols.append("error")

def upload_csv(df, key):
    buf = StringIO()
    df.to_csv(buf, index=False)
    s3.put_object(Bucket=BUCKET, Key=key, Body=buf.getvalue())
    print(f"  ✓ s3://{BUCKET}/{key}")

upload_csv(report[out_cols].sort_values("unmapped", ascending=False), f"{AUDIT_PREFIX}file_report.csv")
upload_csv(unmapped_df, f"{AUDIT_PREFIX}unmapped_values.csv")

print("\nDone! Download from S3.")
