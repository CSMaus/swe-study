# 32. Recommender Systems

> Hierarchy: `32` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 32.1 Core Approaches - 32.1.1 Methods
- 32.2 Pipeline & Practice - 32.2.1 System

---

# 32.1 Core Approaches

## 32.1.1 Methods

### 32.1.1.1 Collaborative filtering & matrix factorization
1. User-item interactions.
2. Memory-based CF (user/item).
3. Matrix factorization (links to 06.2.2.2).
4. Implicit vs explicit feedback.
5. ALS.

### 32.1.1.2 Content-based & hybrid
1. Content features.
2. Hybrid CF + content.
3. Item embeddings (links to 13.2.1.2).
4. Cold-start mitigation.

### 32.1.1.3 Deep & two-tower / sequential
1. Two-tower retrieval (links to 24.1).
2. Neural CF.
3. Sequential/session models (transformers) (links to 16).
4. Wide & Deep / DLRM.

# 32.2 Pipeline & Practice

## 32.2.1 System

### 32.2.1.1 Candidate generation & ranking
1. Retrieval → ranking funnel.
2. ANN for candidate generation (links to 24.1).
3. Ranking models & features.
4. Re-ranking & business rules.
5. Latency at scale.

### 32.2.1.2 Evaluation, cold-start & biases
1. Offline metrics (nDCG/recall) (links to 08.1.1.4).
2. Online A/B (links to 38).
3. Cold-start (user/item).
4. Popularity/position bias & feedback loops.
5. Diversity / novelty (links to 24.5.2.2).
