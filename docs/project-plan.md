# CHPP Optimisation Platform — Project Plan

## Overview

This platform provides set point change recommendations to plant controllers at the Blackwater CHPP. The system predicts plant performance in real-time, identifies opportunities for improvement, and surfaces prioritised recommendations through a dashboard.

The platform is built around four core systems:

1. **Recovery Prediction System** — predicts live recovery rates
2. **Indicator Models** — ML and rule-based models that produce indicators
3. **Recommendation Engine** — consumes indicators, produces prioritised recommendations
4. **Event Tracking System** — tracks recommendation lifecycle and outcomes

---

## System Context

```mermaid
flowchart TB
    operator["👤 Plant Controller\nViews predictions, receives and acts on recommendations"]

    platform["CHPP Optimisation Platform\nPredicts recovery, generates and prioritises\nset point recommendations"]

    ampla["Ampla\nRecovery actuals (4hr plant / 12hr circuit)\n& target recovery"]
    pi["PI System\nReal-time plant trend data (PI tags)"]
    mine["Mine Data\nFeed quality, source, blend information"]
    plc["Plant Controller (PLC)\nReceives set point changes"]

    operator <-->|"Predictions & recommendations\nFeedback, issue tagging"| platform
    operator -->|"Applies set point changes"| plc
    ampla -->|"Recovery actuals & targets"| platform
    pi -->|"Live plant trend data"| platform
    mine -->|"Feed characteristics"| platform

    style platform fill:#438DD5,color:#fff,stroke:#2E6295
    style operator fill:#08427B,color:#fff,stroke:#052E56
    style ampla fill:#999,color:#fff,stroke:#666
    style pi fill:#999,color:#fff,stroke:#666
    style mine fill:#999,color:#fff,stroke:#666
    style plc fill:#999,color:#fff,stroke:#666
```

---

## Container View

```mermaid
flowchart TB
    operator["👤 Plant Controller"]

    subgraph platform ["CHPP Optimisation Platform"]
        direction TB

        dashboard["Dashboard\n(Web Application)\nDisplays live predictions,\nrecommendations, and event history"]
        eventtracker["Event Tracking System\n(Service)\nTracks recommendation lifecycle,\nmonitors outcomes, stores event history"]

        recengine["Recommendation Engine\n(Service)\nCorrelates indicators, prioritises,\nand surfaces recommendations"]

        subgraph models ["Indicator & Prediction Layer"]
            direction LR
            indicators["Indicator Models\n(ML Services)\nMultiple models producing\nindicators from data and predictions"]
            prediction["Recovery Prediction System\n(ML Service)\nPredicts live recovery rates\nfor plant and each circuit"]
        end
    end

    ampla["Ampla"]
    pi["PI System"]
    mine["Mine Data"]

    operator <-->|"Views, interacts,\nfeedback & issue tags"| dashboard
    dashboard <-->|"Recommendations\n& feedback"| recengine
    dashboard <-->|"Event history\n& monitoring"| eventtracker
    dashboard ---|"Live recovery\nestimates"| prediction

    recengine -->|"New events"| eventtracker
    eventtracker -->|"Patterns & history"| recengine
    eventtracker -->|"Closed events\nfor retraining"| indicators

    indicators -->|"Indicators"| recengine
    prediction -->|"Predictions\n& gap analysis"| indicators

    ampla -->|"Recovery actuals\n& targets"| prediction
    pi -->|"Plant trend data"| prediction
    pi -->|"Plant trend data"| indicators
    mine -->|"Feed data"| prediction

    style operator fill:#08427B,color:#fff,stroke:#052E56
    style dashboard fill:#438DD5,color:#fff,stroke:#2E6295
    style recengine fill:#438DD5,color:#fff,stroke:#2E6295
    style eventtracker fill:#438DD5,color:#fff,stroke:#2E6295
    style indicators fill:#438DD5,color:#fff,stroke:#2E6295
    style prediction fill:#438DD5,color:#fff,stroke:#2E6295
    style platform fill:#fff,stroke:#2E6295,stroke-width:2px
    style models fill:#E8F0FE,stroke:#2E6295,stroke-width:1px
    style ampla fill:#999,color:#fff,stroke:#666
    style pi fill:#999,color:#fff,stroke:#666
    style mine fill:#999,color:#fff,stroke:#666
```

---

## System Descriptions

### 1. Recovery Prediction System (Stage 1)

**Purpose:** Predict live recovery rates for the plant and each circuit at all times, filling the gaps between Ampla snapshots.

**Inputs:**
- Ampla recovery actuals — ground truth, 4hr (plant) / 12hr (circuit) intervals
- PI tag trend data — high-frequency plant sensor readings
- Mine data — feed quality and characteristics

**Outputs:**
- Live recovery estimate per circuit and plant-wide → displayed directly in the dashboard
- Recovery predictions → fed into indicator models for gap analysis

**Key considerations:**
- Data alignment: PI tags at high frequency, Ampla at 4hr/12hr, mine data at its own cadence — aggregation strategy needed
- Target recovery: sourced from Ampla in training data, manually entered at shift start in production
- Out of scope for Stage 1: target recovery optimisation — this is purely "what will current settings achieve"

---

### 2. Indicator Models

**Purpose:** Continuously running models that produce indicators from plant data and recovery predictions. These are not recommendations — they are signals that the recommendation engine consumes.

**Types of indicators:**
- ML-based predictions (e.g. recovery gap trending, set point drift)
- Static alarm rules (threshold breaches, out-of-range values)
- Outlier / anomaly detectors
- Pattern matching: "plant looked like X when recovery was good, current state is Y, here's the gap" (initial simple approach)
- Reinforcement learning policies (future evolution — learns optimal set point adjustments)

**Design principles:**
- Each model produces indicators in a common format — models can be swapped in/out without changing downstream systems
- Start simple (similarity/gap-based), evolve to RL as confidence grows
- Both approaches coexist — the recommendation engine weights them differently
- Trial and error expected for which specific models are effective

**Recovery gap analysis:**
- Uses the Stage 1 prediction + target recovery to calculate live vs target gap
- Identifies "good" and "poor" operating regions in the feature space
- Models are trained to suggest moves toward good regions

---

### 3. Recommendation Engine

**Purpose:** Consumes all indicators, correlates them, and surfaces only the most critical or efficient recommendations to the operator.

**Capabilities:**
- **Indicator correlation:** Recognises when multiple indicators firing together imply a different root cause (e.g. two indicators in unison → upstream issue, so recommend upstream action)
- **Memory:** Knows about past patterns and their resolutions from the event history
- **Operator feedback learning:** Over time, weights indicators differently based on what operators act on and what actually works
- **Manual override rules:** Critical indicators can be flagged to always surface immediately, regardless of learned weights
- **Hybrid approach:** Starts rules-based, grows into ML-informed prioritisation as feedback accumulates

**Issue taxonomy:**
- Operators can tag recommendations against issues (e.g. "upstream feed quality", "cyclone blockage")
- Starts with a small predefined taxonomy that operators can extend
- Over time the system learns indicator-to-issue mappings and can suggest issue labels
- Operators confirm or correct — the knowledge base grows organically

---

### 4. Event Tracking System

**Purpose:** Every surfaced recommendation creates an event that is tracked through its full lifecycle.

**Event lifecycle:**
```
Surfaced → Accepted/Detected → Monitoring → Resolved/Failed
```

**Acceptance detection:**
- **Explicit:** Operator clicks accept in the dashboard
- **Implicit:** System detects the recommended set point change was made on the relevant tags without the operator clicking accept (tolerance logic needed — operators may not set the exact recommended value)

**Monitoring phase:**
- Tracks relevant tags from the moment the recommendation is surfaced
- Monitors how indicators and recovery change after the action is taken
- Checks back to confirm if the fix worked

**Event record:**
- What indicators triggered the recommendation
- What was recommended
- What actually changed (tag values before/after)
- Whether recovery improved
- Operator feedback and issue tags
- Full timeline of the event

**Feedback loops:**
- Closed events become training data for indicator models (ML retraining)
- Event history feeds the recommendation engine's memory and correlation learning
- Reviewable audit trail for operational review

---

## Data Flow Summary

```mermaid
flowchart TB
    subgraph Sources
        PI[PI System]
        Ampla[Ampla]
        Mine[Mine Data]
    end

    subgraph Stage1 ["Stage 1 — Prediction"]
        RP[Recovery Prediction]
    end

    subgraph Stage2 ["Stage 2 — Recommendations"]
        IM[Indicator Models]
        RE[Recommendation Engine]
    end

    subgraph Tracking
        ET[Event Tracker]
        IL[Issue Library]
    end

    UI[Dashboard]
    OP["👤 Operator"]

    PI --> RP
    Ampla --> RP
    Mine --> RP
    PI --> IM

    RP -->|predictions + gap| IM
    RP -->|live recovery| UI

    IM -->|indicators| RE
    RE -->|prioritised recs| UI
    RE -->|new events| ET

    UI --> OP
    OP -->|feedback & issue tags| ET
    OP -->|accept/reject| ET
    OP -->|builds| IL

    ET -->|closed events| IM
    ET -->|patterns & history| RE
    IL -->|issue mappings| RE
```

---

## Staging

| Stage | Scope | Dependency |
|-------|-------|------------|
| 1 | Recovery prediction — live estimates for plant and circuits | Data pipeline from PI, Ampla, mine data |
| 2a | Indicator models — simple pattern matching / gap-based | Stage 1 predictions |
| 2b | Recommendation engine — rules-based prioritisation | Indicator models |
| 2c | Event tracking — lifecycle management and feedback capture | Recommendation engine + dashboard |
| 3 | Feedback learning — rec engine learns from operator actions | Event tracking with sufficient history |
| 4 | RL models — reinforcement learning indicators alongside simple models | Sufficient event/outcome data |

---

## Open Questions

- Data alignment strategy: how to aggregate high-frequency PI data against 4hr/12hr Ampla intervals
- Mine data: exact format, frequency, and availability
- Live prediction cadence: near real-time vs regular interval (e.g. every 15 min)
- Circuit modelling: model each circuit independently and roll up, or model plant directly
- Multiple simultaneous events: how to attribute outcomes when actions overlap
- Implicit acceptance tolerance: how fuzzy should set point change matching be
- Starting issue taxonomy: what categories to seed from operator knowledge
- Specific ML model selection: trial and error expected



Recommendations 
https://drive.google.com/file/d/18DZgBAspIhdRSwn5TF76J3LYbC53nxH5/view?usp=sharing