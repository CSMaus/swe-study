# 02. ML Fundamentals & Modeling Workflow

> Hierarchy: `02` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 02.1 Generalization - 02.1.1 Core Concepts · 02.1.2 Data Splitting & Validation
- 02.2 The ML Lifecycle - 02.2.1 Workflow

---

# 02.1 Generalization

## 02.1.1 Core Concepts

### 02.1.1.1 Overfitting vs underfitting
1. Definitions & symptoms.
2. Train vs validation gap.
3. Causes (capacity, data size).
4. Remedies (regularization, more data, simpler model).
5. Learning-curve diagnosis.

### 02.1.1.2 Bias-variance tradeoff
1. Bias vs variance definitions.
2. Decomposition intuition.
3. Model-complexity effect.
4. Tradeoff & sweet spot.
5. Ensembles reducing variance (links to 05).

### 02.1.1.3 Capacity, regularization & generalization
1. Model capacity.
2. Regularization (L1/L2, dropout) (links to 07.2.2.1, 11.1.2.3).
3. Generalization gap.
4. Double descent (brief).
5. Inductive bias.

## 02.1.2 Data Splitting & Validation

### 02.1.2.1 Train/validation/test split
1. Purpose of each split.
2. Split ratios.
3. Stratification.
4. Temporal splits.
5. Held-out test discipline.

### 02.1.2.2 Cross-validation
1. k-fold CV.
2. Stratified/group/time-series CV.
3. Nested CV (links to 09.2.1.1).
4. Cost vs robustness.
5. LOOCV.

### 02.1.2.3 Data leakage
1. Leakage definition & impact.
2. Target leakage.
3. Train-test contamination.
4. Preprocessing leakage (fit on train only).
5. Detecting leakage (too-good results).

# 02.2 The ML Lifecycle

## 02.2.1 Workflow

### 02.2.1.1 Problem framing & baselines
1. Framing as an ML problem (classification/regression/ranking).
2. Choosing target & metric.
3. Simple baselines.
4. Feasibility & data availability.
5. Cost-of-errors / business framing (links to 38).

### 02.2.1.2 Iteration, error analysis & drift
1. Error-analysis workflow.
2. Iterative improvement.
3. Data/concept drift (links to 34).
4. Retraining cadence.
5. Monitoring (links to 34).

### 02.2.1.3 Learning paradigms
1. Supervised.
2. Unsupervised (links to 06).
3. Self-supervised (links to 13, 18).
4. Reinforcement learning (links to 33).
5. Semi-supervised / weak supervision.
