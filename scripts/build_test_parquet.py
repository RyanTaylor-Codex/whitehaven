"""
Build a test Parquet file from 5 tags (offset 1000-2001) to validate
the month + equip_group partitioning strategy.

See docs/parquet-partitioning.md for full strategy.
"""

import sqlite3
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "tags.db"
OUTPUT_DIR = PROJECT_ROOT / "test_parquet"

EQUIP_GROUP_MAP = {
    # CPP sub-groups (plant_area = C)
    "C": {
        "SC": "CPP-Sizing", "SU": "CPP-Sizing", "SB": "CPP-Sizing",
        "SL": "CPP-Sizing", "FE": "CPP-Sizing",
        "FC": "CPP-Flotation", "FI": "CPP-Flotation", "FA": "CPP-Flotation",
        "CE": "CPP-Dewatering", "VP": "CPP-Dewatering", "FP": "CPP-Dewatering",
        "TH": "CPP-Dewatering", "TK": "CPP-Dewatering",
        "PU": "CPP-Pumps",
        "APC": "CPP-APC",
    },
    # Non-CPP areas map to a single group each
    "R": "_ROM",
    "P": "_Product",
}

def get_equip_group(plant_area: str, equip_type: str) -> str:
    mapping = EQUIP_GROUP_MAP.get(plant_area)
    if mapping is None:
        return "Misc"
    if isinstance(mapping, str):
        return mapping
    return mapping.get(equip_type, "CPP-Other")


def load_tags(n=5, offset=1000):
    con = sqlite3.connect(DB_PATH)
    tags = pd.read_sql_query(
        "SELECT tag_name, short_tag, equipment_id, equip_type, plant_area, "
        "device, signal_type, unit_hint, csv_path "
        "FROM tags LIMIT ? OFFSET ?",
        con, params=(n, offset),
    )
    con.close()
    return tags


def load_csv(csv_path: str) -> pd.DataFrame:
    full_path = PROJECT_ROOT / csv_path
    df = pd.read_csv(full_path, parse_dates=["Timestamp"], date_format="%d/%m/%Y %I:%M:%S %p")
    df.rename(columns={"Timestamp": "timestamp", "Value": "value", "PIPoint": "tag_name"}, inplace=True)
    return df[["timestamp", "tag_name", "value"]]


def main():
    tags = load_tags(n=5, offset=1000)
    print(f"Selected {len(tags)} tags:")
    print(tags[["short_tag", "equip_type", "plant_area", "equipment_id"]].to_string(index=False))
    print()

    frames = []
    for _, tag in tags.iterrows():
        print(f"  Reading {tag['short_tag']} ({tag['csv_path']})...")
        csv_df = load_csv(tag["csv_path"])
        # Embed tag metadata
        for col in ["short_tag", "equipment_id", "equip_type", "device", "signal_type", "unit_hint"]:
            csv_df[col] = tag[col]
        csv_df["equip_group"] = get_equip_group(tag["plant_area"], tag["equip_type"])
        csv_df["month"] = csv_df["timestamp"].dt.to_period("M").astype(str)
        frames.append(csv_df)

    combined = pd.concat(frames, ignore_index=True)
    print(f"\nTotal rows: {len(combined):,}")
    print(f"Months: {sorted(combined['month'].unique())}")
    print(f"Equip groups: {sorted(combined['equip_group'].unique())}")

    # Write partitioned parquet
    OUTPUT_DIR.mkdir(exist_ok=True)
    table = pa.Table.from_pandas(combined)
    pq.write_to_dataset(
        table,
        root_path=str(OUTPUT_DIR),
        partition_cols=["month", "equip_group"],
    )

    # Show what was written
    print(f"\nParquet written to {OUTPUT_DIR}/")
    for p in sorted(OUTPUT_DIR.rglob("*.parquet")):
        size_kb = p.stat().st_size / 1024
        print(f"  {p.relative_to(OUTPUT_DIR)} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
