# 39. Python & ML Engineering Tooling

> Hierarchy: `39` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 39.1 Core Stack - 39.1.1 Libraries · 39.1.2 Performance
- 39.2 Code Quality - 39.2.1 Robustness

---

# 39.1 Core Stack

## 39.1.1 Libraries

### 39.1.1.1 NumPy & vectorization
1. ndarrays, dtypes, shapes.
2. Broadcasting.
3. Vectorization vs Python loops.
4. Memory layout / views vs copies.
5. Common operations.

### 39.1.1.2 Pandas & data wrangling
1. DataFrame / Series.
2. groupby / merge / join.
3. Vectorized ops vs apply.
4. Memory / dtype optimization.
5. Performance pitfalls.

### 39.1.1.3 PyTorch essentials & tensors
1. Tensors & devices.
2. autograd (links to 11.1.1.1).
3. nn.Module & training loop.
4. Custom layers / datasets.
5. Common bugs (grad, device placement).

## 39.1.2 Performance

### 39.1.2.1 Async (asyncio)
1. async/await basics.
2. Concurrent API calls (links to 25, backend async).
3. Event loop.
4. Async for I/O-bound LLM calls.

### 39.1.2.2 Profiling & optimization
1. Profiling (cProfile, torch profiler).
2. Bottleneck identification.
3. GIL & multiprocessing.
4. Memory profiling.
5. Vectorization / caching.

# 39.2 Code Quality

## 39.2.1 Robustness

### 39.2.1.1 Typing & Pydantic
1. Type hints.
2. Pydantic validation.
3. Tool-calling schemas (links to 21.1.2.2).
4. Static typing (mypy).
5. Protocols / dataclasses.

### 39.2.1.2 Testing (pytest, mocking, LLM tests)
1. pytest basics.
2. Mocking external / AI APIs.
3. Fixtures & parametrization.
4. Testing ML code (links to 34.2.1.2).
5. LLM/RAG testing & LLM-as-judge (links to 26).
