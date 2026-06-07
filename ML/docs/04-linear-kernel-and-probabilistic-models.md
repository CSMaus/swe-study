# 04. Linear, Kernel & Probabilistic Models

> Hierarchy: `04` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 04.1 Linear Models - 04.1.1 Regression & Classification
- 04.2 Kernel, Instance & Probabilistic - 04.2.1 Kernel & Instance · 04.2.2 Probabilistic

---

# 04.1 Linear Models

## 04.1.1 Regression & Classification

### 04.1.1.1 Linear regression
1. Model form & assumptions.
2. OLS / least squares (links to 07.1.1.1).
3. Interpreting coefficients.
4. Assumptions (linearity, homoscedasticity).
5. R²/residual analysis (links to 08.1.1.3).

### 04.1.1.2 Logistic regression
1. Sigmoid & log-odds.
2. Binary/multiclass (softmax).
3. Cross-entropy loss (links to 07.1.1.2).
4. Coefficient interpretation (odds ratios).
5. Decision threshold.

### 04.1.1.3 Regularized linear (ridge/lasso/elastic-net)
1. Ridge (L2).
2. Lasso (L1) & sparsity/selection.
3. Elastic-net.
4. Regularization-strength tuning.
5. Bias-variance effect (links to 02.1.1.2).

### 04.1.1.4 Generalized linear models
1. GLM framework & link functions.
2. Poisson regression (counts).
3. When GLM vs linear.
4. Exponential-family intuition.

# 04.2 Kernel, Instance & Probabilistic

## 04.2.1 Kernel & Instance

### 04.2.1.1 SVM & kernels
1. Max-margin classifier.
2. Soft margin / C.
3. Kernel trick (RBF, polynomial).
4. Support vectors.
5. Scaling limits on large data.

### 04.2.1.2 kNN
1. Distance-based prediction.
2. Choosing k.
3. Curse of dimensionality.
4. Lazy learning (no training).
5. Scaling/indexing (links to 24.1).

## 04.2.2 Probabilistic

### 04.2.2.1 Naive Bayes
1. Bayes + conditional independence (links to 01.2.1.2).
2. Variants (Gaussian/multinomial/Bernoulli).
3. Text classification use (links to 15.2.1.2).
4. Strengths (fast, small-data).
5. Independence-assumption limits.

### 04.2.2.2 Discriminant analysis & Gaussian processes
1. LDA/QDA.
2. Generative vs discriminative.
3. Gaussian processes (uncertainty).
4. When to use.
