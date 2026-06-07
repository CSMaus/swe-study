# ML Knowledge Taxonomy - Overview

This is the level-1 topic map for the ML track. Each topic below becomes its own
file (`NN-topic-name.md`) containing a 4-level hierarchy:
`N` Topic → `N.1` Subtopic → `N.1.1` Chapter → `N.1.1.1` Subchapter (leaf).
Each leaf carries **15-25 question themes** - descriptions of *what a question
could probe*, foundational and deep angles united. Questions are **not** split by
difficulty; the easy/medium/hard + creative split applies only to coding tasks.

**Design principles:** every level is a strictly narrower partition of its parent
(MECE); at each node we run a completeness pass ("what else lives here?"); the
source matrix/lists are seeds, not limits - coverage spans the whole field. Math
is intentionally shallow (fundamentals only). The LLM cluster is the largest and
deepest. Intersections between topics are allowed and expected.

---

## Pillar A - Foundations *(light; math basics only)*

| # | Topic | Coverage |
|---|---|---|
| 01 | Math & Stats Essentials *(shallow on purpose)* | vectors/matrices intuition, probability, distributions, expectation, gradients - only what's needed to reason, no deep proofs |
| 02 | ML Fundamentals & Modeling Workflow | generalization, bias-variance, over/underfitting, train/val/test, cross-validation, leakage, end-to-end lifecycle |
| 03 | Data: Preparation, Features & Quality | cleaning, encoding, scaling/normalization, imbalanced data, augmentation, labeling, feature stores, versioning |

## Pillar B - Classical / Core ML *(all families)*

| # | Topic | Coverage |
|---|---|---|
| 04 | Linear, Kernel & Probabilistic Models | linear/logistic/ridge/lasso/elastic-net, GLMs, SVM/kernels, kNN, naive Bayes, discriminant analysis, Gaussian processes |
| 05 | Tree-Based Models & Ensembles | decision trees, bagging/random forest, boosting (GBM, XGBoost, LightGBM, CatBoost), stacking/blending |
| 06 | Unsupervised Learning | clustering (k-means, hierarchical, DBSCAN, GMM), dimensionality reduction (PCA, t-SNE, UMAP), anomaly detection, association rules |
| 07 | Optimization & Loss Functions | loss families, gradient descent variants, optimizers (SGD/Adam…), regularization (L1/L2), convergence intuition |
| 08 | Model Evaluation, Metrics & Validation | classification/regression/ranking metrics, ROC-AUC/PR, calibration, CV strategies, significance testing |
| 09 | Model Selection, Tuning & AutoML | hyperparameter search (grid/random/Bayesian), early stopping, AutoML, ensembling for selection |
| 10 | Interpretability & Explainability | feature importance, SHAP, LIME, partial dependence, global vs local explanations |

## Pillar C - Deep Learning

| # | Topic | Coverage |
|---|---|---|
| 11 | Deep Learning Foundations | backprop, activations, initialization, batch/layer norm, dropout/regularization, vanishing/exploding gradients, DL optimizers |
| 12 | Neural Architectures | MLP, CNN, RNN/LSTM/GRU, attention, encoder-decoder, residual/skip connections |
| 13 | Representation Learning & Embeddings | embedding spaces, contrastive/self-supervised learning, transfer learning, similarity |
| 14 | Generative Models | autoencoders/VAEs, GANs, diffusion models, normalizing flows |

## Pillar D - NLP & LLMs *(the key cluster - most depth)*

| # | Topic | Coverage |
|---|---|---|
| 15 | Classical NLP | classic tokenization, TF-IDF/BM25, word2vec/GloVe, sequence models, NER/POS/parsing, text classification |
| 16 | Transformer Architecture & Internals | self/cross/multi-head attention variants, positional encodings (RoPE/ALiBi), KV cache, normalization placement, MoE |
| 17 | Tokenization & Vocabulary | BPE, WordPiece, SentencePiece/Unigram, special tokens, multilingual, token-economics |
| 18 | LLM Pretraining & Scaling | objectives, data curation, scaling laws, compute/parameter tradeoffs, context-length training |
| 19 | LLM Fine-Tuning & Adaptation | full FT, PEFT (LoRA/QLoRA/adapters), instruction tuning, catastrophic forgetting, data mixing |
| 20 | LLM Alignment | RLHF, DPO/IPO, RLAIF, reward modeling, preference data, constitutional methods |
| 21 | Prompt Engineering | zero/few-shot, chain-of-thought, structured output, prompt patterns, robustness, prompt injection basics |
| 22 | LLM Inference & Decoding | sampling (temp/top-k/top-p), beam, greedy, speculative decoding, constrained/structured decoding, repetition control |
| 23 | LLM Serving & Optimization | quantization, KV-cache mgmt, continuous batching, paged attention, vLLM/TGI, throughput vs latency, GPU/hardware |
| 24 | Retrieval-Augmented Generation (RAG) | full pipeline - ingestion, embeddings, vector search, retrieval, reranking, grounded generation, eval, production |
| 25 | Multi-Agent Systems & Agentic Workflows | agent patterns, tool use, planning, memory, state, coordination, conflict, protocols |
| 26 | LLM Evaluation & Observability | benchmarks, LLM-as-judge, eval harnesses, tracing, cost/latency monitoring, regression detection |
| 27 | LLM Safety, Guardrails & Security | jailbreaks, prompt injection, PII/toxicity filters, hallucination mitigation, output validation |
| 28 | Multimodal & Vision-Language Models | image/audio+text models, cross-modal embeddings, multimodal RAG |

## Pillar E - Applied ML Domains

| # | Topic | Coverage |
|---|---|---|
| 29 | Computer Vision | classification, detection, segmentation, ViTs, image generation |
| 30 | Speech & Audio | ASR/STT, TTS, **speech-to-speech**, audio representations, streaming/real-time audio |
| 31 | Time-Series & Forecasting | classical (ARIMA) + ML/DL forecasting, seasonality, anomaly detection |
| 32 | Recommender Systems | collaborative/content filtering, matrix factorization, two-tower, ranking |
| 33 | Reinforcement Learning | MDPs, value/policy methods, Q-learning, policy gradients, bandits |

## Pillar F - Production & Engineering

| # | Topic | Coverage |
|---|---|---|
| 34 | ML Reliability, Monitoring & Drift | I/O validation, data/concept drift, monitoring, shadow/canary, model quality tracking |
| 35 | MLOps: Pipelines, CI/CD & Registries | training pipelines, experiment tracking, model registry, reproducibility, orchestration |
| 36 | Deployment & Inference Infra | Docker, Kubernetes, GPU/memory optimization, batch vs real-time serving, autoscaling |
| 37 | Distributed & Efficient Training | data/model/pipeline parallelism, mixed precision, gradient accumulation, sharding (ZeRO/FSDP) |
| 38 | Experimentation & Causal Inference | A/B testing, uplift modeling, causal inference, online metrics |
| 39 | Python & ML Engineering Tooling | NumPy/Pandas/PyTorch internals, asyncio, typing/Pydantic, pytest/mocking, profiling |

---

## Build status

- [x] `00-overview.md` - this file
- [x] `24-retrieval-augmented-generation.md` - **complete** (all 9 subtopics, ~70 leaves fleshed)
- [x] `16-transformer-architecture-and-internals.md` - complete
- [x] `17-tokenization-and-vocabulary.md` - complete
- [x] `18-llm-pretraining-and-scaling.md` - complete
- [x] `19-llm-fine-tuning-and-adaptation.md` - complete
- [x] `20-llm-alignment.md` - complete
- [x] `21-prompt-engineering.md` - complete
- [x] `22-llm-inference-and-decoding.md` - complete
- [x] `23-llm-serving-and-optimization.md` - complete
- [x] `25-multi-agent-systems-and-agentic-workflows.md` - complete
- [x] `26-llm-evaluation-and-observability.md` - complete
- [x] `27-llm-safety-guardrails-and-security.md` - complete
- [x] `28-multimodal-and-vision-language-models.md` - complete
- [x] **LLM cluster (16-28) complete**
- [x] **Foundations + Classical + DL + Classical NLP (01-15) complete**
  - 01 Math (shallow) · 02 ML Fundamentals · 03 Data · 04 Linear/Kernel/Probabilistic · 05 Trees/Ensembles · 06 Unsupervised · 07 Optimization/Loss · 08 Evaluation/Metrics · 09 Selection/Tuning/AutoML · 10 Interpretability · 11 DL Foundations · 12 Neural Architectures · 13 Representation/Embeddings · 14 Generative Models · 15 Classical NLP
- [x] **Applied domains (29-33) complete** - 29 Computer Vision · 30 Speech & Audio (STT/TTS/S2S) · 31 Time-Series · 32 Recommenders · 33 RL
- [x] **Production & Engineering (34-39) complete** - 34 Reliability/Drift · 35 MLOps · 36 Deployment Infra · 37 Distributed Training · 38 Experimentation/Causal · 39 Python Tooling
- [x] **ALL 39 ML TOPICS COMPLETE**
