# 37. Distributed & Efficient Training

> Hierarchy: `37` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 37.1 Parallelism - 37.1.1 Strategies
- 37.2 Efficiency - 37.2.1 Techniques

---

# 37.1 Parallelism

## 37.1.1 Strategies

### 37.1.1.1 Data parallelism
1. Replicate model, split data.
2. Gradient sync (all-reduce).
3. DDP.
4. Effective batch size / LR scaling (links to 18.2.2.1).
5. Communication overhead.

### 37.1.1.2 Model/tensor/pipeline parallelism
1. Tensor parallelism (links to 23.1.2.2).
2. Pipeline parallelism & bubbles.
3. When the model doesn't fit on one device.
4. 3D parallelism.

### 37.1.1.3 Sharding (ZeRO/FSDP)
1. ZeRO stages.
2. FSDP.
3. Sharding optimizer/grad/params.
4. Offloading (CPU/NVMe).

# 37.2 Efficiency

## 37.2.1 Techniques

### 37.2.1.1 Mixed precision & memory optimization
1. fp16 / bf16 (links to 18.2.2.2).
2. Loss scaling.
3. Gradient checkpointing (links to 11.1.1.1).
4. Gradient accumulation.

### 37.2.1.2 Throughput, scaling & infrastructure
1. GPU utilization / MFU.
2. Interconnect (NVLink / InfiniBand).
3. Data-loading bottlenecks.
4. Cost & scaling efficiency.
5. Fault tolerance & checkpointing.
