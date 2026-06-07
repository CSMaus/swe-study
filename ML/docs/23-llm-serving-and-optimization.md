# 23. LLM Serving & Optimization

> Hierarchy: `23` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 23.1 Inference Optimization - 23.1.1 Memory & Compute · 23.1.2 Throughput Techniques
- 23.2 Serving Systems & Operations - 23.2.1 Serving Stack · 23.2.2 Production Serving

---

# 23.1 Inference Optimization

## 23.1.1 Memory & Compute

### 23.1.1.1 KV-cache management & PagedAttention
1. KV-cache memory (links to 16.3.2.2).
2. PagedAttention - virtual-memory-style paging of the KV cache.
3. Solving memory fragmentation.
4. Prefix/prompt-cache reuse (links to 24.9.1.2).
5. Cache eviction policies.

### 23.1.1.2 Quantization for inference (GPTQ/AWQ/INT8/FP8)
1. Post-training quantization - INT8/INT4/FP8.
2. GPTQ and AWQ methods.
3. Weight-only vs weight+activation quantization.
4. Quality degradation & calibration.
5. Hardware support (e.g. FP8 on H100).
6. KV-cache quantization.

### 23.1.1.3 Compute vs memory-bound, prefill vs decode
1. Prefill (compute-bound) vs decode (memory-bound).
2. Arithmetic intensity.
3. Memory bandwidth as the decode bottleneck.
4. Batching to raise utilization.
5. Disaggregated prefill/decode serving.

## 23.1.2 Throughput Techniques

### 23.1.2.1 Continuous/in-flight batching
1. Continuous batching - adding/removing requests mid-batch.
2. vs static batching.
3. Throughput gains.
4. Scheduling & fairness.
5. Latency impact.

### 23.1.2.2 Parallelism for serving (tensor/pipeline)
1. Tensor parallelism.
2. Pipeline parallelism.
3. When sharding across GPUs is required (model too large).
4. Communication overhead.
5. Contrast with training parallelism (links to 37).

# 23.2 Serving Systems & Operations

## 23.2.1 Serving Stack

### 23.2.1.1 Engines (vLLM/TGI/TensorRT-LLM)
1. vLLM - PagedAttention + continuous batching.
2. TGI, TensorRT-LLM, SGLang.
3. Engine-selection criteria.
4. Features - structured output, speculative, LoRA.
5. Serving benchmarking.

### 23.2.1.2 Multi-LoRA & model multiplexing
1. Serving many LoRA adapters on one base (links to 19.1.2.3).
2. S-LoRA / Punica.
3. Adapter-swap cost.
4. Multi-model routing.

## 23.2.2 Production Serving

### 23.2.2.1 Latency/throughput SLOs (TTFT/TPOT)
1. TTFT - time to first token.
2. TPOT / inter-token latency.
3. Throughput - tokens/sec, requests/sec.
4. Latency vs throughput (batching) tradeoff.
5. Tail latency & p99.

### 23.2.2.2 Autoscaling & cost
1. GPU autoscaling on load.
2. Cold-start (model loading) cost.
3. Cost per token / per request.
4. Spot/preemptible GPUs.
5. Right-sizing GPUs to the model.
