# 09. Model Selection, Tuning & AutoML

> Hierarchy: `09` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 09.1 Hyperparameter Tuning - 09.1.1 Search
- 09.2 Selection & Automation - 09.2.1 Selection · 09.2.2 Automation

---

# 09.1 Hyperparameter Tuning

## 09.1.1 Search

### 09.1.1.1 Grid & random search
1. Grid search.
2. Random search (often more efficient).
3. Search-space design.
4. Computational cost.

### 09.1.1.2 Bayesian optimization
1. Surrogate model + acquisition function.
2. TPE/GP-based (Optuna/Hyperopt).
3. vs grid/random efficiency.
4. Parallelization.

### 09.1.1.3 Early stopping & successive halving
1. Early stopping on validation.
2. Successive halving / Hyperband.
3. ASHA.
4. Budget allocation.

# 09.2 Selection & Automation

## 09.2.1 Selection

### 09.2.1.1 Model selection & nested CV
1. Selection bias from tuning on test.
2. Nested CV (links to 02.1.2.2).
3. Hyperparameter vs model selection.
4. Honest reporting.

## 09.2.2 Automation

### 09.2.2.1 AutoML & NAS
1. AutoML tools (auto-sklearn, AutoGluon).
2. Neural architecture search.
3. Tradeoffs (cost, black-box).
4. When to use.
