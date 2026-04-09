---
name: query-tag-database
description: Query the Whitehaven PostgreSQL RDS tag database (pi_tag_metadata) for equipment, area, and signal information, or verify connectivity
triggers:
  - ping the database
  - ping db
  - check db connection
  - test db
  - database connection
  - what equipment
  - equipment in area
  - which area
  - area number
  - area numbers
  - different area
  - query tags
  - query the database
  - query the tag database
---

All database connectivity and auth is handled by `query_rds.py` (located in `.claude/skills/query-tag-database/query_rds.py`). You only need to write the SQL and call the script via Bash.

## Running a query

```bash
uv run python .claude/skills/query-tag-database/query_rds.py "<SQL here>"
```

Example:
```bash
uv run python .claude/skills/query-tag-database/query_rds.py "SELECT DISTINCT area_number, plant_area_name, COUNT(*) AS tag_count FROM pi_tag_metadata GROUP BY area_number, plant_area_name ORDER BY area_number"
```

## Connectivity check

```bash
uv run python .claude/skills/query-tag-database/query_rds.py "SELECT 1"
```

## Key columns for filtering / grouping

| Column | Description |
|---|---|
| `area_number` | Numeric area code |
| `plant_area` / `plant_area_name` | Short code and full name of the plant area |
| `equipment_type` / `equipment_type_name` | Short code and full name of equipment type |
| `equipment_id` | Specific equipment identifier |
| `stream` / `stream_name` | Process stream |
| `signal_type` / `signal_name` | Signal/measurement type |
| `importance_tier` | Criticality tier |
| `parse_status` | Whether the tag was successfully parsed |

Translate natural-language questions into the appropriate SQL WHERE / GROUP BY clause and run it. Show results as a clean table. If the result is large, summarise and offer to drill down.
