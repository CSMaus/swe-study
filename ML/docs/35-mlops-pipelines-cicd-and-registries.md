# 35. MLOps: Pipelines, CI/CD & Registries

> Hierarchy: `35` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 35.1 Pipelines & Tracking - 35.1.1 Workflow
- 35.2 Delivery - 35.2.1 CI/CD & Registry

---

# 35.1 Pipelines & Tracking

## 35.1.1 Workflow

### 35.1.1.1 Training pipelines & orchestration
1. Pipeline DAGs (Airflow/Kubeflow/Dagster).
2. Steps (ingest→train→eval→deploy).
3. Parameterization & scheduling.
4. Caching / idempotency.

### 35.1.1.2 Experiment tracking
1. Tracking (MLflow / W&B).
2. Params/metrics/artifacts.
3. Comparison & reproducibility.
4. Run organization.

### 35.1.1.3 Reproducibility & data/code versioning
1. Code/data/model versioning (links to 03.2.2.1).
2. Environment (Docker) (links to 36.1.1.2).
3. Seeds / determinism.
4. Lineage.

# 35.2 Delivery

## 35.2.1 CI/CD & Registry

### 35.2.1.1 Model registry & lifecycle
1. Registry & stages.
2. Model metadata / lineage.
3. Approval / promotion.
4. Versioning & rollback.

### 35.2.1.2 CI/CD for ML
1. CI - tests (links to 34.2.1.2).
2. CD - automated deploy.
3. Continuous training.
4. GitOps for ML.
