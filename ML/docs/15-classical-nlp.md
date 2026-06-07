# 15. Classical NLP

> Hierarchy: `15` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 15.1 Text Representation - 15.1.1 Representations
- 15.2 Tasks & Models - 15.2.1 Sequence Models & Tasks

---

# 15.1 Text Representation

## 15.1.1 Representations

### 15.1.1.1 Tokenization & preprocessing (classical)
1. Whitespace/rule-based tokenization.
2. Stemming / lemmatization.
3. Stopword removal.
4. Normalization (lowercase, punctuation).
5. vs subword tokenization (links to 17).

### 15.1.1.2 Bag-of-words & TF-IDF
1. Bag-of-words.
2. TF-IDF weighting.
3. Sparsity & vocabulary.
4. BM25 (links to 24.1.3.3).
5. Limits (no semantics/order).

### 15.1.1.3 Word embeddings (word2vec/GloVe)
1. word2vec (CBOW / skip-gram).
2. GloVe.
3. Analogies / vector arithmetic.
4. Static vs contextual (links to 16).
5. OOV handling (fastText).

# 15.2 Tasks & Models

## 15.2.1 Sequence Models & Tasks

### 15.2.1.1 Sequence labeling (POS/NER)
1. POS tagging.
2. Named-entity recognition.
3. HMM / CRF.
4. BIO tagging.
5. Use in pipelines (links to 24.3.1.3).

### 15.2.1.2 Text classification & sentiment
1. Classification pipeline.
2. Sentiment analysis.
3. Classical models (NB/SVM) (links to 04).
4. Text feature engineering.
5. Evaluation (links to 08).

### 15.2.1.3 Language models (n-gram) & evaluation
1. n-gram language models.
2. Smoothing.
3. Perplexity (links to 18.1.1.1).
4. Limits → neural LMs.
5. Classical metrics (BLEU/ROUGE) (links to 26.1.1.2).
