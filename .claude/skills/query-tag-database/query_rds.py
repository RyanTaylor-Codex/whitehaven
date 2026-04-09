#!/usr/bin/env python3
"""Run a SQL query against the Whitehaven RDS pi_tag_metadata table.

Usage:
    uv run python scripts/query_rds.py "SELECT DISTINCT area_number FROM pi_tag_metadata ORDER BY area_number"
"""

import os
import sys

os.environ["AWS_STS_REGIONAL_ENDPOINTS"] = "regional"
os.environ["AWS_DEFAULT_REGION"] = "ap-southeast-2"

import boto3
import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

RDSHOST = "database-1-vpc.cluster-c78kaikug94k.ap-southeast-2.rds.amazonaws.com"
DB_USER = "postgres"
DB_NAME = "postgres"
REGION = "ap-southeast-2"


def get_engine():
    client = boto3.client("rds", region_name=REGION)
    token = client.generate_db_auth_token(
        DBHostname=RDSHOST, Port=5432, DBUsername=DB_USER, Region=REGION
    )
    return create_engine(
        f"postgresql://{DB_USER}:{quote_plus(token)}@{RDSHOST}:5432/{DB_NAME}?sslmode=require"
    )


def main():
    if len(sys.argv) < 2:
        print("Usage: query_rds.py \"<SQL>\"", file=sys.stderr)
        sys.exit(1)

    sql = sys.argv[1]

    try:
        engine = get_engine()
        with engine.connect() as conn:
            df = pd.read_sql(text(sql), conn)
        print(df.to_string(index=False))
    except Exception as e:
        print(f"✗ Query failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
