# 07. Optimization & Loss Functions

> Hierarchy: `07` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 07.1 Loss Functions - 07.1.1 Losses
- 07.2 Optimization - 07.2.1 Gradient Methods · 07.2.2 Regularization & Convergence

---

# 07.1 Loss Functions

## 07.1.1 Losses

### 07.1.1.1 Regression losses (MSE/MAE/Huber)
1. MSE (outlier sensitivity).
2. MAE (robustness).
3. Huber (hybrid).
4. Choosing by problem.

### 07.1.1.2 Classification losses (cross-entropy, hinge)
1. Cross-entropy / log loss.
2. Binary vs categorical.
3. Hinge loss (SVM).
4. Focal loss (imbalance) (links to 03.2.1.1).
5. Label smoothing.

### 07.1.1.3 Ranking & contrastive losses
1. Pairwise/listwise ranking losses.
2. Contrastive/triplet (links to 13.1.1.3, 24.2.1.3).
3. InfoNCE.
4. Use in retrieval/embeddings.

# 07.2 Optimization

## 07.2.1 Gradient Methods

### 07.2.1.1 Gradient descent variants
1. Batch vs SGD vs mini-batch.
2. Batch-size effects (links to 18.2.2.1).
3. Stochasticity & noise.
4. Convergence behavior.

### 07.2.1.2 Optimizers (momentum, Adam)
1. Momentum.
2. RMSProp/Adagrad.
3. Adam/AdamW.
4. Adaptive vs SGD generalization debate.
5. Optimizer-state memory (links to 19.1.1.1).

### 07.2.1.3 Learning rate schedules
1. Warmup.
2. Decay (cosine, step).
3. Cyclical / one-cycle.
4. LR finding.
5. Effect on convergence/stability.

## 07.2.2 Regularization & Convergence

### 07.2.2.1 L1/L2 regularization
1. L2 (weight decay).
2. L1 (sparsity).
3. Elastic-net.
4. Geometric intuition.
5. Link to overfitting (links to 02.1.1.3).

### 07.2.2.2 Convergence & convexity
1. Convex vs non-convex.
2. Local minima / saddle points.
3. Vanishing/exploding gradients (links to 11.1.2.2).
4. Convergence criteria.
5. Loss-landscape intuition.
