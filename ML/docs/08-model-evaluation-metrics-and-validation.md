# 08. Model Evaluation, Metrics & Validation

> Hierarchy: `08` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 08.1 Metrics - 08.1.1 Classification & Regression · 08.1.2 Calibration
- 08.2 Validation & Comparison - 08.2.1 Comparison

---

# 08.1 Metrics

## 08.1.1 Classification & Regression

### 08.1.1.1 Classification metrics (accuracy/precision/recall/F1)
1. Accuracy & its pitfalls (imbalance).
2. Precision/recall.
3. F1 / Fβ.
4. Confusion matrix.
5. Multiclass averaging (macro/micro/weighted).

### 08.1.1.2 ROC-AUC & PR-AUC
1. ROC curve & AUC.
2. PR curve (imbalance) (links to 03.2.1.1).
3. ROC vs PR choice.
4. Threshold selection.
5. Interpretation.

### 08.1.1.3 Regression metrics
1. RMSE/MAE.
2. R² / adjusted R².
3. MAPE & pitfalls.
4. Residual analysis.

### 08.1.1.4 Ranking metrics
1. nDCG, MAP, MRR (links to 24.8.1.1).
2. Precision@k.
3. Use in recsys/retrieval (links to 32, 24).

## 08.1.2 Calibration

### 08.1.2.1 Probability calibration
1. Calibration definition.
2. Reliability diagrams.
3. Platt / isotonic.
4. Expected calibration error.
5. Why calibration matters.

# 08.2 Validation & Comparison

## 08.2.1 Comparison

### 08.2.1.1 Significance testing & confidence intervals
1. Comparing models statistically.
2. Confidence intervals on metrics.
3. Bootstrap.
4. Multiple comparisons.
5. Practical vs statistical significance.

### 08.2.1.2 Baselines & error analysis
1. Baselines (majority, random).
2. Error analysis by slice.
3. Subgroup/fairness slices (links to 10.2.1.1).
4. Failure-case study.
