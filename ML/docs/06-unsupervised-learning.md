# 06. Unsupervised Learning

> Hierarchy: `06` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 06.1 Clustering - 06.1.1 Methods · 06.1.2 Evaluation
- 06.2 Dimensionality Reduction & Other - 06.2.1 Dimensionality Reduction · 06.2.2 Other

---

# 06.1 Clustering

## 06.1.1 Methods

### 06.1.1.1 k-means
1. Assign/update algorithm.
2. Choosing k (elbow, silhouette).
3. k-means++ initialization.
4. Assumptions (spherical, scale-sensitive).
5. Limitations.

### 06.1.1.2 Hierarchical clustering
1. Agglomerative/divisive.
2. Linkage methods.
3. Dendrograms.
4. When to use.

### 06.1.1.3 Density-based (DBSCAN) & GMM
1. DBSCAN - density, eps/minPts, noise points.
2. Arbitrary shapes, no preset k.
3. GMM - soft clustering via EM.
4. GMM vs k-means.

## 06.1.2 Evaluation

### 06.1.2.1 Cluster evaluation & choosing k
1. Internal metrics (silhouette, Davies-Bouldin).
2. External metrics (ARI, NMI).
3. Choosing k.
4. Stability.

# 06.2 Dimensionality Reduction & Other

## 06.2.1 Dimensionality Reduction

### 06.2.1.1 PCA
1. Variance maximization / eigen-decomposition.
2. Dimensionality reduction (links to 24.2.1.2).
3. Explained variance.
4. Whitening (links to 24.2.3.3).
5. Linear limits.

### 06.2.1.2 t-SNE / UMAP
1. Nonlinear visualization.
2. t-SNE pitfalls (perplexity, distorted global distance).
3. UMAP speed & global structure.
4. Embedding visualization (links to 13).

## 06.2.2 Other

### 06.2.2.1 Anomaly detection
1. Methods (isolation forest, one-class SVM, autoencoders).
2. Supervised vs unsupervised.
3. Threshold/contamination.
4. Use cases (fraud, monitoring) (links to 34).

### 06.2.2.2 Association rules & matrix factorization
1. Association rules (Apriori, support/confidence).
2. Matrix factorization (links to 32).
3. Use cases.
