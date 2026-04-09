"""Shared bootstrap for all notebooks in the SageMaker workspace.

Usage: %run ../config/setup.py
"""
import os

os.environ['AWS_DEFAULT_REGION'] = 'ap-southeast-2'
os.environ['AWS_STS_REGIONAL_ENDPOINTS'] = 'regional'

import boto3
import pandas as pd
from io import StringIO

BUCKET = 'ampla-iqt-blackwater-data-dev-486152588687'
REGION = 'ap-southeast-2'

s3 = boto3.client('s3', region_name=REGION)


def load_from_s3(prefix: str, filename: str) -> pd.DataFrame:
    """Load a CSV from S3 into a DataFrame."""
    key = f"{prefix}{filename}"
    obj = s3.get_object(Bucket=BUCKET, Key=key)
    return pd.read_csv(StringIO(obj['Body'].read().decode('utf-8')))


def save_to_s3(df: pd.DataFrame, prefix: str, filename: str) -> None:
    """Save a DataFrame as CSV to S3."""
    csv_buf = df.to_csv(index=False)
    s3.put_object(Bucket=BUCKET, Key=f"{prefix}{filename}", Body=csv_buf)


def list_s3_files(prefix: str) -> list[str]:
    """List all object keys under a prefix."""
    resp = s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix)
    return [obj['Key'] for obj in resp.get('Contents', [])]


print(f"Connected to s3://{BUCKET} in {REGION}")
