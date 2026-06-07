# 36. Deployment & Inference Infra

> Hierarchy: `36` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 36.1 Serving - 36.1.1 Patterns
- 36.2 Production Operations - 36.2.1 Operations

---

# 36.1 Serving

## 36.1.1 Patterns

### 36.1.1.1 Batch vs online vs streaming
1. Batch inference.
2. Online / real-time serving.
3. Streaming inference.
4. Choosing by latency/throughput.

### 36.1.1.2 Containerization & orchestration
1. Docker (links to backend Docker topic).
2. Kubernetes serving.
3. Serving frameworks (TorchServe, Triton, KServe, BentoML, Ray Serve).
4. Environment consistency.

### 36.1.1.3 Hardware (GPU/CPU) & resource optimization
1. GPU vs CPU serving.
2. Memory optimization.
3. Quantization / distillation / pruning (links to 23).
4. Cost.

# 36.2 Production Operations

## 36.2.1 Operations

### 36.2.1.1 Scaling & autoscaling
1. Horizontal / vertical scaling.
2. Autoscaling, incl. GPU (links to 23.2.2.2).
3. Load balancing.
4. Cold-start.

### 36.2.1.2 Release strategies (canary/shadow/flags)
1. Canary releases.
2. Shadow / A-B (links to 38).
3. Feature flags.
4. Blue-green.
5. Rollback & blast radius.
