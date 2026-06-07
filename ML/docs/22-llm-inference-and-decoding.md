# 22. LLM Inference & Decoding

> Hierarchy: `22` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 22.1 Decoding Strategies - 22.1.1 Sampling & Search · 22.1.2 Controlled & Efficient Decoding
- 22.2 Inference Behavior - 22.2.1 Generation Dynamics

---

# 22.1 Decoding Strategies

## 22.1.1 Sampling & Search

### 22.1.1.1 Greedy & beam search
1. Greedy decoding - argmax each step.
2. Beam search - keeping top-b hypotheses.
3. Beam use - strong for translation, weak for open-ended generation.
4. Length normalization in beam search.
5. Beam vs sampling - diversity tradeoffs.

### 22.1.1.2 Temperature, top-k, top-p (nucleus)
1. Temperature - logit scaling, randomness control.
2. Top-k sampling.
3. Top-p / nucleus sampling.
4. Min-p and newer methods.
5. Combining them and interaction effects.
6. Creativity vs coherence.

### 22.1.1.3 Repetition control & penalties
1. Repetition penalty.
2. Frequency/presence penalties.
3. No-repeat n-gram blocking.
4. Degeneration / repetition loops.
5. Quality tradeoffs.

## 22.1.2 Controlled & Efficient Decoding

### 22.1.2.1 Constrained/structured decoding
1. Grammar-constrained decoding.
2. JSON/schema enforcement (links to 21.1.2.2).
3. Logit masking / FSM-guided generation.
4. Tools - Outlines, guidance, lm-format-enforcer.
5. Overhead and quality impact of constraints.

### 22.1.2.2 Speculative decoding
1. Speculative decoding - draft proposes, target verifies.
2. Acceptance/rejection preserving the target distribution.
3. Speedup factors.
4. Medusa / self-speculative / n-gram variants.
5. Draft-model selection.

# 22.2 Inference Behavior

## 22.2.1 Generation Dynamics

### 22.2.1.1 Autoregressive generation & stopping
1. Token-by-token generation.
2. Stop sequences & EOS.
3. Max-token limits.
4. Prefill vs decode phases (links to 23.1.1.3).
5. Streaming output.

### 22.2.1.2 Determinism & reproducibility
1. Seeds & sampling determinism.
2. Non-determinism from batching/hardware/floating-point.
3. temperature=0 not fully deterministic in practice.
4. Reproducing outputs for eval/debugging.

### 22.2.1.3 Hallucination & confidence at decode time
1. Token logprobs as confidence.
2. Confidence calibration.
3. Hallucination relation to sampling settings.
4. Uncertainty estimation - entropy, self-consistency (links to 21.1.2.1).
5. Logprobs for downstream filtering.
