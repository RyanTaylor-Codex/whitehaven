#!/usr/bin/env python3
"""Create tags.db with schema and indexes. Idempotent — safe to re-run."""

import sqlite3
import sys
from pathlib import Path

db_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "tags.db"

conn = sqlite3.connect(db_path)
conn.executescript("""
CREATE TABLE IF NOT EXISTS tags (
    tag_name        TEXT PRIMARY KEY,
    short_tag       TEXT NOT NULL,
    plant_area      TEXT,
    plant_area_desc TEXT,
    equip_type      TEXT,
    equip_type_desc TEXT,
    area_number     TEXT,
    equipment_id    TEXT,
    stream          TEXT,
    stream_desc     TEXT,
    module          TEXT,
    device          TEXT,
    device_desc     TEXT,
    signal_type     TEXT,
    signal_desc     TEXT,
    instance        TEXT,
    unit_hint       TEXT,
    csv_path        TEXT NOT NULL,
    source_folder   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS unclassified (
    tag_name      TEXT PRIMARY KEY,
    short_tag     TEXT NOT NULL,
    reason        TEXT,
    csv_path      TEXT NOT NULL,
    source_folder TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_plant_area   ON tags(plant_area);
CREATE INDEX IF NOT EXISTS idx_equip_type   ON tags(equip_type);
CREATE INDEX IF NOT EXISTS idx_equipment_id ON tags(equipment_id);
CREATE INDEX IF NOT EXISTS idx_area_number  ON tags(area_number);
CREATE INDEX IF NOT EXISTS idx_stream       ON tags(stream);
CREATE INDEX IF NOT EXISTS idx_module       ON tags(module);
CREATE INDEX IF NOT EXISTS idx_signal_type  ON tags(signal_type);
CREATE INDEX IF NOT EXISTS idx_device       ON tags(device);
""")
conn.close()
print(f"Database ready: {db_path}")
