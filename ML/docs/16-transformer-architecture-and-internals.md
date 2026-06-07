# 16. Transformer Architecture & Internals

> Hierarchy: `16` Topic → `16.x` Subtopic → `16.x.y` Chapter → `16.x.y.z` Subchapter (leaf).
> Each leaf carries question themes (foundational + deep). Not split by difficulty.

## Tree
- 16.1 Attention Mechanisms - 16.1.1 Core Attention · 16.1.2 Attention Variants & Efficiency
- 16.2 Architecture Components - 16.2.1 Block Structure · 16.2.2 Positional Information · 16.2.3 Embedding & Output Layers
- 16.3 Architecture Families & Scaling - 16.3.1 Model Types · 16.3.2 Sparse & Efficient · 16.3.3 Long-Context

---

# 16.1 Attention Mechanisms

## 16.1.1 Core Attention

### 16.1.1.1 Scaled dot-product attention
1. QKV formulation - attention as weighted retrieval of values by query-key similarity.
2. Scaling by √d_k - preventing softmax saturation as dimension grows.
3. Softmax over scores - turning similarities into a distribution.
4. Soft dictionary-lookup intuition.
5. Complexity - O(n²·d) time/memory in sequence length; the core scaling problem.
6. Masking - causal/padding masks setting scores to −∞.
7. Attention dropout - regularization on weights.
8. Numerical stability - max-subtraction, fp16 overflow.

### 16.1.1.2 Multi-head attention
1. Parallel heads - multiple attention subspaces.
2. Head-dimension split - d_model / h per head.
3. Why multiple heads - different relations/positions per head.
4. Concat + output projection - recombining heads.
5. Head redundancy & pruning - many heads contribute little.
6. Interpretability - induction heads, syntactic heads.
7. Parameter/compute cost of projections.

### 16.1.1.3 Self vs cross attention
1. Self-attention - a sequence attending to itself.
2. Cross-attention - decoder attending to encoder outputs.
3. Where each appears in encoder-decoder.
4. Cross-attention in multimodal - text attending to image features (links to 28).
5. Q vs K/V sourcing - which inputs supply which.
6. Cross-attention for external context injection.

## 16.1.2 Attention Variants & Efficiency

### 16.1.2.1 Sparse & local attention
1. Sparse patterns - fixed/strided/block-local.
2. Sliding-window attention - local context (Longformer/Mistral).
3. Global tokens - few tokens attending everywhere.
4. Motivation - reducing O(n²) for long sequences.
5. Quality tradeoff - losing long-range interactions.
6. BigBird/Longformer - local+global+random combos.

### 16.1.2.2 Linear & kernelized attention
1. Linear attention - kernel feature maps avoiding the n² matrix.
2. Performer/Linformer - random-feature/low-rank approximations.
3. State-space models - Mamba/S4 as alternatives.
4. Quality gap - approximations underperforming full attention.
5. Recurrent reformulation - linear attention as an RNN at inference.

### 16.1.2.3 FlashAttention & IO-aware attention
1. FlashAttention - tiling to keep attention in SRAM, never materializing the n² matrix.
2. IO-aware view - memory bandwidth, not FLOPs, is the bottleneck.
3. Exact, not approximate - same output, less memory/time.
4. Versions - FlashAttention-2/3 improvements.
5. Enabling longer context.
6. Backward pass - recomputation to save memory.

### 16.1.2.4 Grouped-query / multi-query attention (GQA/MQA)
1. MQA - shared K/V across heads, smaller KV cache.
2. GQA - head groups share K/V (middle ground).
3. KV-cache reduction - why it matters for inference (links to 23, 16.3.2.2).
4. Quality vs memory - GQA preserving quality better than MQA.
5. Adoption - Llama-2/3 and modern LLMs.

# 16.2 Architecture Components

## 16.2.1 Block Structure

### 16.2.1.1 Residual connections & layer arrangement
1. Residual/skip connections - enabling deep stacking.
2. Block layout - attention + FFN sublayers.
3. Depth scaling - number of layers.
4. Residual-stream view - the information highway.
5. Gradient flow - preventing vanishing gradients (links to 11).

### 16.2.1.2 Normalization (LayerNorm/RMSNorm, pre/post)
1. LayerNorm - normalizing across features.
2. RMSNorm - cheaper, no mean-centering, modern default.
3. Pre-LN vs post-LN - training stability, why pre-LN dominates.
4. Placement effects - gradients, warmup needs.
5. Role in deep-transformer training stability.

### 16.2.1.3 Feed-forward networks & activations (GeLU/SwiGLU)
1. Position-wise FFN - per-token MLP, ~4× expansion.
2. Activations - ReLU/GeLU/SwiGLU.
3. Gated units (SwiGLU) - modern default and why.
4. FFN holding the bulk of parameters.
5. FFN-as-key-value-memory interpretability.

## 16.2.2 Positional Information

### 16.2.2.1 Absolute & learned positional encodings
1. Why positions are needed - attention is permutation-invariant.
2. Sinusoidal encodings - fixed, original transformer.
3. Learned absolute embeddings.
4. Poor length extrapolation.
5. How positions enter - adding vs concatenating.

### 16.2.2.2 Relative & rotary (RoPE)
1. Relative position - encoding token-to-token distance.
2. RoPE - rotating Q/K by position to get relativeness.
3. Why RoPE dominates - extrapolation, no extra params.
4. RoPE scaling - NTK/linear interpolation for context extension (links to 16.3.3.1).
5. Implementation - rotation applied to Q/K.

### 16.2.2.3 ALiBi & context-length extrapolation
1. ALiBi - linear distance bias on attention scores.
2. Train-short-infer-long extrapolation.
3. RoPE vs ALiBi tradeoffs.
4. Context-extension methods - position interpolation, YaRN.
5. Length-generalization limits.

## 16.2.3 Embedding & Output Layers

### 16.2.3.1 Token embeddings & weight tying
1. Embedding table - vocab × d_model.
2. Weight tying - sharing input embeddings with output projection.
3. Embedding memory of large vocabularies (links to 17.1.2.1).
4. Initialization & scaling.

### 16.2.3.2 LM head & logits
1. LM head - hidden state → vocab logits.
2. Softmax & temperature → probabilities (links to 22).
3. Logit processing - bias, masking, penalties.
4. Large-vocab projection cost.

# 16.3 Architecture Families & Scaling

## 16.3.1 Model Types

### 16.3.1.1 Encoder / decoder / encoder-decoder
1. Encoder-only (BERT) - bidirectional, understanding tasks.
2. Decoder-only (GPT) - causal, generation; the LLM default.
3. Encoder-decoder (T5) - seq2seq.
4. Choosing architecture by task.
5. Why decoder-only dominates LLMs.

### 16.3.1.2 Causal vs bidirectional masking
1. Causal mask - no attention to future tokens.
2. Bidirectional - full context for understanding.
3. Prefix-LM - bidirectional prefix + causal continuation.
4. Masking tied to training objective (links to 18).

## 16.3.2 Sparse & Efficient Architectures

### 16.3.2.1 Mixture-of-Experts (MoE)
1. MoE concept - many expert FFNs, route each token to a few.
2. Routing/gating - top-k expert selection.
3. Sparse activation - more params, constant per-token compute.
4. Load balancing - auxiliary loss, avoiding expert collapse.
5. Examples - Mixtral, DeepSeek-MoE.
6. Inference cost - memory for all experts, routing overhead (links to 23).

### 16.3.2.2 KV cache & memory at inference
1. KV cache - caching past keys/values to skip recompute.
2. Memory cost - batch×seq×layers×heads×d.
3. GQA/MQA reducing it (links to 16.1.2.4).
4. PagedAttention managing cache memory (links to 23).
5. The KV-cache memory wall for long context.

## 16.3.3 Long-Context Architectures

### 16.3.3.1 Context-length scaling techniques
1. Position interpolation - extending RoPE context.
2. YaRN/NTK scaling - better extension.
3. Continued pretraining for length.
4. Sliding-window/sparse for long context (links to 16.1.2.1).
5. Evaluation - needle-in-haystack (links to 24.7.3.1).

### 16.3.3.2 Attention cost & memory scaling
1. Quadratic compute/memory in sequence length.
2. Memory wall - activations and KV cache.
3. FlashAttention mitigation (links to 16.1.2.3).
4. Long-context cost tradeoffs (links to 24.7.3.1).
5. GPU memory bounding context length.
