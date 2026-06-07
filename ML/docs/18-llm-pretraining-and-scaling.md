# 18. LLM Pretraining & Scaling

> Hierarchy: `18` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 18.1 Pretraining Objectives & Data - 18.1.1 Objectives · 18.1.2 Pretraining Data
- 18.2 Scaling & Training Dynamics - 18.2.1 Scaling Laws · 18.2.2 Training Dynamics

---

# 18.1 Pretraining Objectives & Data

## 18.1.1 Objectives

### 18.1.1.1 Causal language modeling
1. Next-token prediction objective.
2. Teacher forcing during training.
3. Autoregressive factorization of sequence probability.
4. Cross-entropy over vocab (links to 07, 16.2.3.2).
5. Why CLM scales for generation.
6. Perplexity as the training metric.

### 18.1.1.2 Masked & denoising objectives
1. MLM (BERT) - predicting masked tokens.
2. Span corruption (T5) - denoising spans.
3. MLM vs CLM - understanding vs generation (links to 16.3.1.1).
4. Prefix-LM / UL2 mixed objectives.
5. Why generative LLMs favor CLM.

## 18.1.2 Pretraining Data

### 18.1.2.1 Data curation & filtering
1. Web-scale corpora - Common Crawl, curated sets.
2. Quality filtering - classifiers and heuristics.
3. Toxicity/PII filtering (links to 27).
4. Language filtering.
5. Benchmark decontamination - removing test leakage.
6. Synthetic data in pretraining.

### 18.1.2.2 Deduplication & quality
1. Exact and near-dup dedup (MinHash) (links to 24.3.3.1).
2. Why dedup helps - less memorization, more efficiency.
3. Quality vs quantity tradeoff.
4. Document quality scoring.

### 18.1.2.3 Data mixture & domain weighting
1. Mixture weights - web/code/books/math proportions.
2. Upsampling high-quality domains.
3. Code data improving reasoning.
4. Epochs vs unique tokens.
5. Curriculum/ordering effects.

# 18.2 Scaling & Training Dynamics

## 18.2.1 Scaling Laws

### 18.2.1.1 Compute-optimal scaling (Chinchilla)
1. Scaling laws - loss vs params/data/compute power laws.
2. Chinchilla - ~20 tokens/param compute-optimal ratio.
3. Kaplan vs Chinchilla.
4. Compute-budget allocation.
5. Inference cost - over-training small models for cheap serving.

### 18.2.1.2 Emergent abilities & limits
1. Emergent abilities at scale.
2. Emergence vs metric-artifact debate.
3. In-context-learning emergence.
4. Diminishing returns / data wall.
5. Scaling reasoning capability.

## 18.2.2 Training Dynamics

### 18.2.2.1 Optimization at scale
1. AdamW at scale (links to 07).
2. LR schedules - warmup + cosine decay.
3. Batch size - critical batch size, gradient noise.
4. Gradient accumulation (links to 37).
5. Weight decay & regularization.

### 18.2.2.2 Stability
1. Loss spikes & divergence.
2. Mixed precision - bf16/fp16, loss scaling (links to 37).
3. Gradient clipping.
4. Init & normalization for stability (links to 16.2.1.2).
5. Recovery - checkpoint rollback, skipping bad batches.

### 18.2.2.3 Context-length & curriculum
1. Training sequence length & packing.
2. Document packing & attention masking.
3. Length curriculum - short then long.
4. Long-context continued pretraining (links to 16.3.3.1).
