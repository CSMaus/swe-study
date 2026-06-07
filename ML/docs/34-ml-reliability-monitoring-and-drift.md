# 34. ML Reliability, Monitoring & Drift

> Hierarchy: `34` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 34.1 Monitoring - 34.1.1 Quality & Drift
- 34.2 Reliability Practice - 34.2.1 Operations

---

# 34.1 Monitoring

## 34.1.1 Quality & Drift

### 34.1.1.1 Data & concept drift
1. Data drift vs concept drift.
2. Detection (PSI, KS, KL divergence).
3. Label-delay challenge.
4. Embedding drift (links to 24.2.3.2).
5. Retraining triggers.

### 34.1.1.2 Model performance monitoring
1. Proxy metrics without labels.
2. Delayed ground truth.
3. Segment/slice monitoring.
4. Dashboards & SLOs.
5. Online metrics (links to 26.2.1.2).

### 34.1.1.3 Input/output validation & guardrails
1. Schema/range validation.
2. Input anomaly detection.
3. Output guardrails (links to 27).
4. Confidence thresholds (links to 22.2.1.3).

# 34.2 Reliability Practice

## 34.2.1 Operations

### 34.2.1.1 Alerting, retraining & incident response
1. Alerting on drift/quality.
2. Retraining pipelines & triggers (links to 35).
3. Rollback (links to 36).
4. Post-mortems.

### 34.2.1.2 Testing ML systems
1. Data tests.
2. Model tests (behavioral, invariance).
3. Regression testing on golden sets.
4. CI for ML (links to 35, 39.2.1.2).
