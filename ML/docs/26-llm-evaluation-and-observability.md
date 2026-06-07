# 26. LLM Evaluation & Observability

> Hierarchy: `26` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 26.1 Evaluation Methods - 26.1.1 Benchmarks & Metrics · 26.1.2 LLM-as-Judge & Human Eval
- 26.2 Production Observability - 26.2.1 Monitoring

---

# 26.1 Evaluation Methods

## 26.1.1 Benchmarks & Metrics

### 26.1.1.1 Capability benchmarks & contamination
1. Benchmarks - MMLU, GPQA, GSM8K, HumanEval, etc.
2. Benchmark saturation.
3. Data contamination / leakage.
4. Benchmark gaming.
5. Holistic suites (HELM).

### 26.1.1.2 Task metrics (NLG, classification)
1. NLG metrics - BLEU/ROUGE/METEOR and their limits.
2. BERTScore / semantic metrics.
3. Classification metrics (links to 08).
4. Code eval - pass@k, execution-based.
5. Exact-match / F1 for QA.

## 26.1.2 LLM-as-Judge & Human Eval

### 26.1.2.1 LLM-as-judge design & biases
1. Judge setup & rubrics (links to 24.8.2.2).
2. Position/verbosity/self-preference bias.
3. Pairwise vs pointwise judging.
4. Calibration & human correlation.
5. Judge-model choice & cost.
6. Reference-based vs reference-free.

### 26.1.2.2 Human eval & arenas
1. Human-preference evaluation.
2. Chatbot Arena / Elo ranking.
3. Annotation quality & agreement.
4. Cost & scale.
5. Bias in human evaluation.

# 26.2 Production Observability

## 26.2.1 Monitoring

### 26.2.1.1 Tracing, logging & cost tracking
1. Tracing LLM calls (links to 24.8.3.1).
2. Token/cost logging.
3. Latency monitoring.
4. Tools - LangSmith/Langfuse/Phoenix/Helicone.
5. Prompt/response logging & privacy (links to 27).

### 26.2.1.2 Online quality, drift & feedback
1. Production quality monitoring.
2. Model/version drift (provider updates).
3. User-feedback capture.
4. Regression detection on prompt/model change.
5. Continuous/online eval (links to 24.8.3.2).
