# 03. Data: Preparation, Features & Quality

> Hierarchy: `03` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 03.1 Data Preparation - 03.1.1 Cleaning & Transformation · 03.1.2 Feature Engineering
- 03.2 Data Quality & Management - 03.2.1 Quality · 03.2.2 Management

---

# 03.1 Data Preparation

## 03.1.1 Cleaning & Transformation

### 03.1.1.1 Missing values & imputation
1. Missingness types (MCAR/MAR/MNAR).
2. Imputation (mean/median/mode, model-based).
3. Missingness indicators.
4. Dropping vs imputing.
5. Imputation leakage (fit on train) (links to 02.1.2.3).

### 03.1.1.2 Scaling & normalization
1. Standardization (z-score).
2. Min-max normalization.
3. When scaling matters (distance/gradient) vs not (trees).
4. Robust scaling (outliers).
5. Fit on train only.

### 03.1.1.3 Categorical encoding
1. One-hot encoding.
2. Label/ordinal encoding.
3. Target/mean encoding (+ leakage).
4. High-cardinality (hashing, embeddings).
5. Unseen categories at inference.

### 03.1.1.4 Outliers
1. Detection (z-score, IQR).
2. Treatment (clip, remove, transform).
3. Model impact.
4. Domain-driven decisions.

## 03.1.2 Feature Engineering

### 03.1.2.1 Feature creation & transformation
1. Domain features & interactions.
2. Transformations (log, polynomial, binning).
3. Datetime/cyclical features.
4. Text/categorical → numeric.
5. Automated feature engineering.

### 03.1.2.2 Feature selection
1. Filter methods (correlation, mutual information).
2. Wrapper methods (RFE).
3. Embedded (L1, tree importance) (links to 10).
4. Curse of dimensionality.
5. Multicollinearity/redundancy.

# 03.2 Data Quality & Management

## 03.2.1 Quality

### 03.2.1.1 Imbalanced data
1. Class-imbalance problem.
2. Resampling (SMOTE, under/over).
3. Class weights.
4. Threshold tuning.
5. Imbalance metrics (PR-AUC) (links to 08.1.1.2).

### 03.2.1.2 Data augmentation
1. Augmentation for images/text/audio (links to 29, 15, 30).
2. Synthetic data.
3. When augmentation helps.
4. Risks (distribution shift).

### 03.2.1.3 Labeling & annotation
1. Annotation guidelines & quality.
2. Inter-annotator agreement.
3. Weak/programmatic labeling.
4. Active learning.
5. Label-noise handling.

## 03.2.2 Management

### 03.2.2.1 Data versioning & feature stores
1. Data versioning (DVC) (links to 35).
2. Feature stores (online/offline).
3. Train-serve skew.
4. Reproducibility (links to 35).
5. Lineage.
