# 05. Tree-Based Models & Ensembles

> Hierarchy: `05` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 05.1 Trees & Bagging - 05.1.1 Decision Trees · 05.1.2 Bagging
- 05.2 Boosting & Combination - 05.2.1 Boosting · 05.2.2 Combination

---

# 05.1 Trees & Bagging

## 05.1.1 Decision Trees

### 05.1.1.1 Tree construction & splitting
1. Recursive splitting.
2. Split criteria (Gini, entropy, MSE).
3. Information gain.
4. Categorical/numeric splits.
5. Greedy construction.

### 05.1.1.2 Overfitting, pruning & regularization
1. Trees overfit easily.
2. Max depth / min samples.
3. Cost-complexity pruning.
4. Instability / high variance.
5. Interpretability (links to 10.1.1.1).

## 05.1.2 Bagging

### 05.1.2.1 Random forest
1. Bagging + feature subsampling.
2. Variance reduction (links to 02.1.1.2).
3. Out-of-bag error.
4. Feature importance & bias (links to 10).
5. Hyperparameters (n_trees, depth).

# 05.2 Boosting & Combination

## 05.2.1 Boosting

### 05.2.1.1 Gradient boosting fundamentals
1. Sequential fitting to residuals.
2. Boosting as gradient descent in function space (links to 07).
3. Learning rate & n_estimators.
4. Bias reduction vs RF variance reduction.
5. Overfitting & regularization.

### 05.2.1.2 XGBoost / LightGBM / CatBoost
1. XGBoost - regularization, second-order.
2. LightGBM - histogram, leaf-wise, speed.
3. CatBoost - categorical handling, ordered boosting.
4. Key hyperparameters.
5. Why GBDTs dominate tabular data.

## 05.2.2 Combination

### 05.2.2.1 Stacking & blending
1. Stacking - meta-learner over base models.
2. Blending vs stacking.
3. Out-of-fold predictions (avoid leakage) (links to 02.1.2.3).
4. Base-model diversity.
5. Cost vs gain.
