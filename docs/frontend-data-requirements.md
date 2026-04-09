# Frontend Data Requirements

This document defines the data requirements for the frontend application. The UI is organised around the three-tier ML output hierarchy: production degradations surface equipment issues, which each have recommendations.

---

## 1. KPI Values

Pre-computed values displayed on screen representing current plant performance.

**Source:** DynamoDB? Regular SQL?
**Update frequency:** Calculated via pipeline every 30s?
**Access pattern:** Direct DB read — nearest timestamp for Phase 1A

### KPIs

| KPI | Description | Source Epic |
|-----|-------------|-------------|
| Overall Stability | Calculated value from other KPIs? |
| Plant Recovery | Calculated from plant IO | EPIC-04 |
| Coarse DMC 1 Recovery % | Requires Adams Calcs | |
| Coarse DMC 2 Recovery % | Requires Adams Calcs | |
| Fine Spiral Recovery % | Requires Adams Calcs | |
| Flotation Recovery % | Requires Adams Calcs | |
| Last Lab Ash Reading | Straight from AMPLA | |
| Predicted Ash Reading | Our current ash prediction | |
| Target Ash Reading | Straight from AMPLA | |
| Per Circuit Ash (hard as only 12hr samples) | |

### Data Shape

```json
{
  "kpi_id": "throughput",
  "value": 842,
  "unit": "tph",
  "bucket": "High",
  "timestamp": "2026-03-26T03:00:00Z"
}
```

**Bucket classifications:** Best, High, Average, Below Average, Low, Off

> Bucket thresholds are asymmetric around average — defined with process engineering input (Adam). See EPIC-03 for detail.

---

## 2. Production Degradations, Equipment Issues & Recommendations

The three ML layers produce a linked hierarchy of records. The frontend loads active production degradations, expands to see the equipment issues causing each one, and expands further to see recommendations for each issue.

**Source:** DynamoDB
**Notifications:** DynamoDB Streams → Lambda → webhook to frontend on new/updated records
**Access pattern:** Query active degradations, sorted by severity/timestamp

### Frontend Usage Flow

1. Load active `ProductionDegradation` records (KPIs out of spec)
2. For each degradation, load linked `EquipmentIssue` records
3. For each equipment issue, load linked `Recommendation` records
4. If a recommendation is expanded: call `GET /trends` using the `trend_queries` array to display supporting charts

---

### 2a. Production Degradation

A KPI that has moved into Below Average or worse at plant or circuit level.

```json
{
  "degradation_id": "deg-20260326-001",
  "created_at": "2026-03-26T02:30:00Z",
  "status": "active",
  "kpi_id": "recovery",
  "kpi_label": "Coarse DMC 1 Recovery %",
  "circuit": "DMC Coarse Circuit 1",
  "bucket": "Below Average",
  "value": 68.2,
  "unit": "%",
  "target": 74.0
}
```

---

### 2b. Equipment Issue

An equipment problem attributed as a cause of a production degradation. One degradation can have multiple equipment issues.

```json
{
  "issue_id": "iss-20260326-001",
  "degradation_id": "deg-20260326-001",
  "created_at": "2026-03-26T02:35:00Z",
  "status": "active",
  "equipment_id": "CPU007",
  "equipment_name": "Cyclone Pump 007",
  "circuit": "DMC Coarse Circuit 1",
  "issue_description": "Abnormal pressure differential — tags CPU007DC01_PV01 and CPU007ME1C01_PV01 outside normal range",
  "confidence": 0.78,
  "anomalous_tags": [
    { "tag": "BMABWM.PLC.BW_CPU007DC01_PV01", "description": "Medium Density PV", "deviation": "+0.08 above normal range" },
    { "tag": "BMABWM.PLC.BW_CPU007ME1C01_PV01", "description": "Flow PV", "deviation": "-12% below normal range" }
  ]
}
```

---

### 2c. Recommendation

A suggested set point change to resolve an equipment issue, with historical evidence. One equipment issue can have multiple recommendations.

```json
{
  "recommendation_id": "rec-20260326-001",
  "issue_id": "iss-20260326-001",
  "degradation_id": "deg-20260326-001",
  "created_at": "2026-03-26T02:45:00Z",
  "status": "active",
  "equipment_id": "CPU007",
  "equipment_name": "Cyclone Pump 007",
  "circuit": "DMC Coarse Circuit 1",
  "action": "Reduce medium density set point by 0.02",
  "evidence": {
    "occurrences": 4,
    "total_similar": 5,
    "avg_kpi_improvement": "2.3% recovery improvement within 2 hours",
    "lookback_period": "3 months"
  },
  "confidence": 0.82,
  "trend_queries": [
    {
      "label": "Medium Density Set Point",
      "tag": "BMABWM.PLC.BW_CPU007DC01_SP01",
      "start": "2026-03-25T02:45:00Z",
      "end": "2026-03-26T02:45:00Z"
    },
    {
      "label": "Medium Density PV",
      "tag": "BMABWM.PLC.BW_CPU007DC01_PV01",
      "start": "2026-03-25T02:45:00Z",
      "end": "2026-03-26T02:45:00Z"
    }
  ]
}
```

The `trend_queries` array links recommendations to the Trend API (requirement 3). Each entry contains the tag name and time window the frontend should query to display supporting trend charts.

---

## 3. Trend Data (Tag Time Series API)

API that queries the silver layer parquet data in S3, returning time series data for specific tags over specific time ranges. Called by the frontend using the `trend_queries` from a recommendation.

**Source:** Silver layer Iceberg tables via query engine
**Access pattern:** REST API — frontend sends tag + time range, receives time series
**Query engine:** TBD

### API Contract

**Endpoint:** `GET /trends`

**Request parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| tag | string | yes | IoT tag name (e.g. `BMABWM.PLC.BW_CPU007DC01_SP01`) |
| start | ISO 8601 | yes | Start of time range |
| end | ISO 8601 | yes | End of time range |
| aggregation? | string | no | `raw`, `hourly`, `daily` (default: `raw`) |

**Response:**
```json
{
  "tag": "BMABWM.PLC.BW_CPU007DC01_SP01",
  "start": "2026-03-25T02:45:00Z",
  "end": "2026-03-26T02:45:00Z",
  "aggregation": "hourly",
  "data": [
    { "timestamp": "2026-03-25T03:00:00Z", "value": 1.42 },
    { "timestamp": "2026-03-25T04:00:00Z", "value": 1.43 }
  ]
}
```

---

## Recommendation Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Active : Model creates recommendation
    Active --> InProgress : User accepts
    Active --> Dismissed : User dismisses
    Active --> Resolved : Issue resolved (monitored)
    InProgress --> Resolved : Issue resolved (monitored)
    InProgress --> Failed : Issue not resolved
```

---

## Open Items

- [ ] Finalise all three schemas with UI/UX team (EPIC-10)
- [ ] Evaluate query engine latency for trend API — Athena cold starts may be problematic (EPIC-09)
- [ ] Define aggregation defaults — should frontend default to hourly or let the API decide based on time range?
- [ ] Authentication and access control for trend API (EPIC-12)
- [ ] Webhook/notification mechanism for record updates — confirm DynamoDB Streams + Lambda approach
- [ ] How many active degradations / issues / recommendations to surface at once — prioritisation logic
