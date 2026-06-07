# 24. Retrieval-Augmented Generation (RAG)

> **Hierarchy:** `24` Topic → `24.1` Subtopic → `24.1.1` Chapter → `24.1.1.1`
> Subchapter (leaf). Each leaf carries 15-25 question **themes** (what a question
> could probe - not the question). Themes unite foundational and deep/obscure
> angles. Questions are not split by difficulty.
>
> **Status:** full tree below; **Subtopic 24.1 fully fleshed**; 24.2-24.9 are
> named (MECE) placeholders to be fleshed next.

---

## Full tree (map)

- **24.1 Vector Search & Indexing** *(fleshed)*
  - 24.1.1 ANN Index Families & Structures
  - 24.1.2 Index Lifecycle & Operations
  - 24.1.3 Search Execution & Tuning
  - 24.1.4 Vector Database Systems
- **24.2 Embeddings & Representation**
  - 24.2.1 Embedding Models · 24.2.2 Generation Pipeline · 24.2.3 Quality & Evaluation
- **24.3 Ingestion, Parsing & Chunking**
  - 24.3.1 Document Ingestion & Parsing · 24.3.2 Chunking Strategies · 24.3.3 Corpus Management
- **24.4 Query Understanding & Transformation**
  - 24.4.1 Query Rewriting & Expansion · 24.4.2 Query Routing & Decomposition
- **24.5 Reranking & Result Fusion**
  - 24.5.1 Rerankers · 24.5.2 Fusion & Selection
- **24.6 Context Assembly & Generation**
  - 24.6.1 Context Construction · 24.6.2 Grounded Generation
- **24.7 Advanced RAG Architectures**
  - 24.7.1 Structured & Graph RAG · 24.7.2 Iterative & Agentic RAG · 24.7.3 Long-Context & Memory
- **24.8 Evaluation & Observability**
  - 24.8.1 Retrieval Evaluation · 24.8.2 End-to-End Evaluation · 24.8.3 Observability
- **24.9 Production: Cost, Latency, Freshness & Security**
  - 24.9.1 Performance & Cost · 24.9.2 Freshness & Scale · 24.9.3 Security & Governance

---

# 24.1 Vector Search & Indexing

## 24.1.1 ANN Index Families & Structures

### 24.1.1.1 Graph-based indexes (HNSW, NSG, DiskANN/Vamana)

1. **HNSW layered structure & level math** - skip-list analogy, exponential layer thinning, `mL = 1/ln(M)` as the optimal level-normalization constant and its effect on expected search hops.
2. **Degree caps & reverse-edge re-pruning** - `M`/`Mmax`/`Mmax0`, re-pruning a neighbor list when an insert exceeds the cap, in-degree vs out-degree asymmetry and its recall effect.
3. **`efConstruction` / `efSearch` as beam widths** - best-first beam-search equivalence, superlinear build-time growth in `efConstruction`, the `efSearch ≥ k` floor.
4. **Neighbor-selection heuristic variants** - naive top-`M` vs occlusion/diversity pruning, `extendCandidates`/`keepPrunedConnections`, and how dropping them collapses long-range navigability.
5. **Small-world navigability theory** - Kleinberg's result, why greedy routing is `O(log N)` only under the right long-link distribution, graph-diameter intuition.
6. **Greedy-descent failure & backtracking** - local-minimum traps, the dynamic candidate list as escape, out-of-distribution queries blowing up path length.
7. **Connectivity & silently unreachable nodes** - disconnected components from aggressive pruning, guards via `keepPrunedConnections` and entry-point design.
8. **Insertion cost & order dependence** - `O(log N · M · efC)` insert, and why insertion order changes the final graph and recall on identical data.
9. **Deletion without native support** - tombstones, dangling in-bound edges, recall decay, FreshDiskANN long-term + temp-index merging.
10. **In-place vector updates** - re-embedding one doc: delete-and-reinsert vs edge repair, why true update is rare.
11. **Entry-point & hubness effects** - single top node as hot path, hub nodes in high dimensions, randomized/multiple entry points.
12. **NSG monotonic graphs** - building from an approximate kNN graph, monotonic-search property, medoid navigation, lower memory than HNSW, static nature.
13. **Vamana `alpha` & RobustPrune** - `alpha > 1` keeping longer edges for low-hop SSD-friendly traversal in a single flat graph.
14. **DiskANN serving I/O model** - PQ vectors in RAM for routing, full vectors on SSD, beam search as batched random reads, read amplification, hot-node caching.
15. **Memory-footprint accounting** - per node: vector (`d·4` B) + links (`~M·4` B) + codebooks; when links dominate vectors; RAM sizing for N vectors.
16. **Memory layout & cache locality** - CSR-like adjacency, pointer-chasing cache misses, node reordering for locality, neighbor-list prefetch.
17. **Distance-compute dominance** - SIMD/AVX kernels, visited-set bitset cost, approximate routing distances (PQ) with exact final rerank.
18. **Non-metric inner product** - MIPS has no triangle inequality, weakening graph monotonicity; MIPS→L2 reductions and ScaNN anisotropic-quantization crossover.
19. **Quantization & graph build** - HNSW over PQ/scalar vectors vs full + rerank; building on quantized vs full-precision distances and compounding recall loss.
20. **Data-distribution pathologies** - near-duplicate cliques, clustered data starving long links, intrinsic-vs-ambient dimensionality.
21. **Incremental drift vs batch rebuild** - streaming-built graph diverging from all-at-once build; when divergence justifies a rebuild.
22. **Filtered-search selectivity regimes** - brute force beating filtered-ANN at low selectivity; bitmap pre-filter, in-graph predicates, ACORN, recall collapse when filters disconnect the graph.
23. **GPU graph indexes (CAGRA)** - GPU-oriented construction and parallel traversal; why serial greedy descent maps poorly to GPUs.
24. **Build parallelism & consistency** - per-neighbor-list locking, epoch/RCU versioning, non-bit-reproducibility across thread counts, concurrent build-while-serving.
25. **Recall measurement without ground truth** - sampling exact neighbors, self-recall, detecting silent regressions after deploys/compactions.
26. **Multi-vector / late interaction** - ColBERT/PLAID over graph indexes, centroid-interaction pruning, per-token storage blow-up.
27. **Persistence, load & warmup** - serializing topology+vectors, format versioning, mmap vs full-load cold-start latency.
28. **Library-specific behavior** - hnswlib vs FAISS-HNSW vs Lucene HNSW vs pgvector HNSW: param names, pre-allocated `max_elements`, resize cost.
29. **SLA tuning & failure smells** - the `efSearch` recall/latency knee, OOM from oversized `M`, post-mass-delete recall cliffs, hot entry point skewing p99.

### 24.1.1.2 Inverted-file / clustering indexes (IVF, IVF-PQ)

1. **Coarse quantizer & Voronoi cells** - k-means partitioning into `nlist` cells, assigning each vector to its nearest centroid.
2. **`nlist` sizing** - rules of thumb (~`√N` to `16·√N`), tradeoff between cell count and per-cell scan cost.
3. **`nprobe` knob** - number of cells searched as the recall/latency dial, and the recall cliff at low `nprobe`.
4. **Training the quantizer** - sample size, why training data must match the indexed distribution, retraining triggers on drift.
5. **The cell-boundary problem** - true neighbors landing in unprobed adjacent cells; how multi-probe / higher `nprobe` mitigate.
6. **IVF-PQ residual encoding** - PQ on residuals within a cell, why it beats PQ on raw vectors.
7. **IVFADC (asymmetric distance)** - precomputed per-cell distance tables, query left unquantized, table lookup per code.
8. **Imbalanced clusters** - skewed data producing huge/tiny cells, load imbalance, rebalancing.
9. **Memory model** - centroids + inverted lists + optional codes; comparison to graph-index memory.
10. **Build cost** - k-means training cost vs HNSW build, parallelizability, GPU training.
11. **Add/update behavior** - appending to lists is cheap; when centroids go stale and need retraining.
12. **Deletes & fragmentation** - removing from lists, tombstones, list fragmentation over time.
13. **Joint `nlist`/`nprobe` tuning** - the recall surface, why more cells needs proportionally more probes.
14. **IVF vs graph indexes** - IVF's lower memory & faster build vs typically lower recall at equal latency; when to prefer each.
15. **Coarse-quantizer alternatives** - IVF-HNSW (HNSW as the coarse quantizer), inverted multi-index (IMI), residual quantization.
16. **GPU IVF** - FAISS-GPU batched throughput, when GPU IVF beats CPU graph search.

### 24.1.1.3 Quantization & compression (PQ, OPQ, scalar, binary)

1. **Scalar quantization** - int8/fp16 per-dimension, range calibration, 2-4× memory savings at minimal recall loss.
2. **Product Quantization (PQ)** - splitting a vector into `m` subvectors, a k-means codebook per subspace, code = `m` bytes.
3. **PQ memory math** - `m` subquantizers × `nbits` → compression ratio (e.g. 768-d float ≈ 3 KB → 96 B).
4. **Asymmetric vs symmetric distance** - ADC (query unquantized) vs SDC; accuracy vs precompute tradeoff.
5. **OPQ** - learning a rotation to decorrelate dimensions before splitting, and the recall gain.
6. **Distance-approximation error** - how quantization biases distances; reranking with full vectors to recover top-k.
7. **Codebook training** - sample requirements, distribution match, retraining on drift.
8. **Binary quantization & Hamming** - 1-bit/dim, XOR+popcount distance, extreme compression, large recall loss, mandatory rerank.
9. **Residual / additive quantization** - RQ/LSQ multi-codebook methods, higher accuracy at more compute.
10. **Matryoshka + quantization** - truncating dimensions then quantizing; stacking compression methods.
11. **When compression pays** - memory-bound vs recall-bound regimes; billion-scale forcing PQ.
12. **Recall-recovery pipeline** - quantized ANN shortlist → exact rerank on full vectors (held on disk/RAM).
13. **SIMD-accelerated PQ distance** - precomputed lookup tables, throughput, cache effects.
14. **Compression × index family** - PQ pairing with IVF; quantizing graph-index vectors and the recall impact.
15. **Calibration & outliers** - outlier dimensions wrecking scalar-quantization ranges; per-channel calibration.

### 24.1.1.4 Hashing & tree indexes (LSH, KD-tree, Annoy)

1. **LSH fundamentals** - locality-sensitive hash families where collision probability rises with similarity.
2. **Hash families per metric** - random-hyperplane (cosine), p-stable (L2), MinHash (Jaccard).
3. **Amplification** - AND/OR construction, `L` tables × `k` hashes, tuning precision vs recall.
4. **LSH memory & query cost** - many hash tables inflating memory; bucket-scan cost.
5. **Why LSH lost to graphs** - generally worse recall/latency than HNSW in practice; where it still wins (streaming, theoretical guarantees, dedup).
6. **KD-trees** - axis-aligned splits, exact NN in low dimensions, exponential degradation with dimensionality.
7. **Curse of dimensionality for trees** - why KD-trees collapse to brute force beyond ~20 dimensions.
8. **Ball / VP-trees** - metric-tree alternatives and where they help.
9. **Annoy** - random-projection forest, `n_trees` vs accuracy, mmap-friendly static index.
10. **Annoy build/serve model** - static build, memory-mapped read-only, no incremental add (Spotify-scale usage).
11. **Random projection** - Johnson-Lindenstrauss distance preservation under dimensionality reduction.
12. **Tree-forest search** - multiple trees, priority queue across trees, candidate union.
13. **Static vs dynamic** - most tree/hash indexes are build-once; implications for changing corpora.
14. **Use-case fit** - near-duplicate detection (MinHash/LSH), low-dim geometric data (KD-tree), simple mmap deploys (Annoy).
15. **Cross-family comparison** - recall/latency/memory/update tradeoffs across LSH vs tree vs graph vs IVF.

## 24.1.2 Index Lifecycle & Operations

### 24.1.2.1 Build cost & construction

1. **Time complexity by family** - HNSW `O(N log N · M · efC)`, IVF k-means `O(N · nlist · iters)`, PQ codebook training.
2. **Peak build memory** - holding all vectors + links/centroids; builds often need more RAM than serving.
3. **Build parallelism** - multi-threaded inserts, GPU training for IVF/PQ, scaling across cores.
4. **Build vs serve resource split** - building offline on big machines, serving on smaller ones; cost implications.
5. **Batch vs streaming build** - bulk-build quality vs incremental insertion; insertion-order effects.
6. **Determinism & reproducibility** - thread-count non-determinism, seeds, reproducible benchmarks.
7. **Training-set sampling** - how many vectors to train centroids/codebooks on; diminishing returns.
8. **Build-time parameters** - `efConstruction`, `M`, `nlist`, `n_trees` and their cost-vs-quality curves.
9. **Estimating build time/cost** - back-of-envelope for N vectors of dim `d` on given hardware.
10. **Checkpointing long builds** - resuming, partial builds for huge corpora.
11. **Build/serve amortization** - spending more build time to lower serve latency/memory; amortizing over query volume.
12. **Distributed build** - sharded build across machines, merging shard indexes.

### 24.1.2.2 Incremental updates, deletes, compaction

1. **Cheap-insert support by family** - IVF (append to list), HNSW (insert with degradation), static (none).
2. **Insertion quality drift** - graph degradation over many inserts; periodic-rebuild need.
3. **Delete mechanisms** - hard delete vs tombstone/soft delete; engine support differences.
4. **Tombstone accumulation** - wasted memory, scan-over-deleted overhead, recall skew.
5. **Compaction** - reclaiming deleted space, rebuilding fragmented lists/graphs, triggers.
6. **Update = delete + insert** - re-embedding a doc, cost, consistency during the swap.
7. **Streaming/freshness designs** - FreshDiskANN long-term + temp index, periodic merge.
8. **Concurrency** - inserting while serving, locking, snapshot isolation, read-your-writes.
9. **Batch vs trickle updates** - batching for build quality vs latency-to-freshness.
10. **Index-health monitoring** - recall regression after many updates, fragmentation metrics.
11. **Segment-based indexes** - Lucene-style immutable segments + merges (Elasticsearch/OpenSearch).
12. **Cost of freshness** - tradeoff between freshness SLA and rebuild/compaction overhead.

### 24.1.2.3 Rebuild triggers & reindex migrations

1. **Full-rebuild triggers** - data drift, accumulated deletes, parameter retuning, corruption.
2. **Embedding-model change** - full re-embed + reindex; the most expensive migration.
3. **Vector versioning** - tagging vectors by model version, supporting multiple versions during migration.
4. **Dual-write / backfill** - building the new index alongside the old, backfilling historical data.
5. **Zero-downtime migration** - shadow index, traffic shifting, atomic cutover.
6. **Validating a new index** - recall comparison vs old, A/B on retrieval quality before cutover.
7. **Dimensionality change** - moving to a different embedding dim; storage/schema migration.
8. **Metric change** - switching cosine↔dot↔L2, renormalization, why it forces a rebuild.
9. **Rollback plan** - keeping the old index until the new one is validated.
10. **Cost & scheduling** - when to rebuild (off-peak), incremental vs full, compute budget.
11. **Partial reindex** - reindexing only affected shards/namespaces.
12. **Metadata/filter migration** - keeping payloads and filters consistent across reindex.

### 24.1.2.4 Persistence, snapshots, warmup, atomic swap

1. **Serialization formats** - saving graph topology / centroids / codes + vectors; format versioning.
2. **Load time & mmap** - memory-mapping vs full load, lazy page-in, first-query cold latency.
3. **Warmup strategies** - pre-touching pages, synthetic-query warmup, cache priming.
4. **Snapshots & backups** - point-in-time snapshots, restore time, RPO/RTO.
5. **Atomic swap** - building a new index then switching the pointer; avoiding torn reads.
6. **Durability** - surviving crashes, WAL for inserts, index-vs-source consistency.
7. **Replication** - replicas for HA, cross-replica consistency, replica warmup.
8. **Disk vs RAM persistence** - on-disk indexes (DiskANN) vs in-memory checkpointed to disk.
9. **Cross-version compatibility** - loading indexes built by older library versions.
10. **Memory-mapped sharing** - multiple processes sharing one mmap'd index.
11. **Startup orchestration** - load → warm → health-check → accept traffic.

## 24.1.3 Search Execution & Tuning

### 24.1.3.1 Recall/latency/memory tradeoffs & parameter tuning

1. **The three-way tradeoff** - recall vs latency vs memory; you generally pick two.
2. **Per-family knobs** - `efSearch` (HNSW), `nprobe` (IVF), `n_trees`/`search_k` (Annoy), `L` (LSH).
3. **Recall/latency curves** - measuring and reading the knee; diminishing returns.
4. **Tuning to an SLA** - target recall@k at a p99 latency budget.
5. **Reranking to buy recall** - overfetch + exact rerank vs raising `ef`/`nprobe`.
6. **Memory-budget tuning** - quantization level, `M`, vector precision to fit RAM.
7. **Query-time vs build-time params** - which to set when, and their interactions.
8. **Throughput vs latency** - query batching, concurrency, tail latency.
9. **Hardware effects** - CPU SIMD, cache size, NUMA, GPU and their effect on the curve.
10. **Benchmarking methodology** - ann-benchmarks, ground truth, avoiding overfit to one dataset.
11. **Adaptive parameters** - per-query `nprobe`/`ef` based on query difficulty.
12. **Production monitoring** - tracking recall proxies and latency, alerting on regressions.

### 24.1.3.2 Distance metrics & normalization

1. **Metric choices** - cosine, dot/inner product, Euclidean L2 and their semantics.
2. **Metric must match training** - using the metric the embedding model was trained for.
3. **Normalization equivalences** - L2-normalizing makes dot ≡ cosine and monotonic with L2; when to normalize.
4. **Inner product is non-metric** - no triangle inequality; implications for index assumptions.
5. **MIPS reductions** - transforming max-inner-product to L2/cosine (extra-dimension trick).
6. **Mixed-norm pitfalls** - un-normalized vectors biasing dot-product retrieval toward long vectors.
7. **Metric support by index** - which engines/indexes support which metrics.
8. **Custom/learned metrics** - Mahalanobis, learned distances, and index compatibility.
9. **Numerical precision** - fp16/int8 effects on distance accuracy and ties.
10. **Sparse vs dense distance** - BM25/dot for sparse vs cosine for dense; hybrid scoring.
11. **Score calibration** - converting raw scores to comparable/probabilistic scales for fusion.

### 24.1.3.3 Filtered / hybrid search execution

1. **Pre-filter vs post-filter** - filter-then-search vs search-then-filter; recall/latency tradeoffs.
2. **Selectivity regimes** - low selectivity → brute force wins; high → ANN; the crossover.
3. **The connectivity break** - filters removing path-critical graph nodes, recall collapse, mitigations.
4. **In-index predicates** - ACORN, filtered HNSW, IVF cell filtering.
5. **Bitmap / inverted-index filters** - combining metadata bitmaps with vector traversal.
6. **Overfetch strategy** - retrieving `k×` then filtering; choosing the multiplier.
7. **Hybrid dense + sparse** - combining BM25 and vector search; score fusion (RRF, weighted).
8. **Hybrid execution engines** - Elasticsearch/OpenSearch, Weaviate hybrid, Qdrant filtering.
9. **Filter-cardinality estimation** - planning pre vs post based on estimated match count.
10. **Range & geo filters** - numeric/geo predicates alongside vectors.
11. **Multi-tenant filtering** - namespace/tenant filters as a high-selectivity special case.
12. **Correctness vs approximation** - guaranteeing all filtered matches vs approximate filtered recall.

### 24.1.3.4 Sharding, partitioning & scale-out

1. **When to shard** - single-node memory/QPS limits; vector-count thresholds.
2. **Partitioning strategies** - random/hash, by tenant/namespace, by semantic cluster.
3. **Scatter-gather** - querying all shards and merging top-k; latency = slowest shard.
4. **Query routing** - directing queries to relevant shards (semantic routing) to avoid full scatter.
5. **Replication for QPS & HA** - read replicas, consistency, replica lag.
6. **Top-k merge correctness** - global top-k from per-shard top-k; per-shard over-retrieval.
7. **Rebalancing** - adding shards, moving vectors, resharding cost.
8. **Tail latency** - straggler shards, hedged requests, timeouts.
9. **Memory vs shard count** - per-shard overhead, optimal shard size.
10. **Cross-shard filters & metadata** - consistency of filtering across shards.
11. **Distributed vector DBs** - how Milvus/Weaviate/Qdrant/Vespa partition and coordinate.
12. **Cost model** - node count vs latency vs availability.

## 24.1.4 Vector Database Systems

### 24.1.4.1 Engine landscape (FAISS, pgvector, Pinecone, Weaviate, Milvus, Qdrant)

1. **Library vs database** - FAISS/hnswlib (libraries) vs full vector DBs (persistence, filtering, API).
2. **pgvector** - vectors in Postgres, HNSW/IVFFlat, SQL+vector, limits at scale.
3. **Managed (Pinecone)** - serverless vs pods; managed vs self-host tradeoffs.
4. **Weaviate / Milvus / Qdrant** - feature comparison: index types, filtering, hybrid, multi-tenancy.
5. **Search engines with vectors** - Vespa, Elasticsearch, OpenSearch and their hybrid strengths.
6. **Index-type support per engine** - which support HNSW/IVF/PQ/DiskANN.
7. **Selection criteria** - scale, filtering needs, ops burden, cost, ecosystem fit.
8. **Embedded vs server** - in-process (FAISS/Chroma) vs client-server architectures.
9. **SQL-integrated vs specialized** - pgvector convenience vs specialized-engine performance.
10. **API/feature surface** - upsert, filtering, hybrid, namespaces, metadata payloads.
11. **Lock-in & portability** - migrating between engines, standard interfaces.
12. **Maturity & ops** - community, durability guarantees, observability.

### 24.1.4.2 Storage, persistence & memory architecture

1. **In-memory vs on-disk vs hybrid** - RAM-resident graphs vs DiskANN; cost/latency.
2. **Memory architecture** - vectors + index structures + payloads/metadata layout.
3. **Quantization for capacity** - engine-level compression to fit more vectors per node.
4. **Tiered storage** - hot in RAM, cold on SSD/object store.
5. **WAL & durability** - write-ahead logs, crash recovery, fsync tradeoffs.
6. **Memory estimation** - sizing nodes for N vectors of dim `d` plus overhead.
7. **Payload/metadata storage** - co-located vs separate store; impact on filtering speed.
8. **mmap & page cache** - OS-level caching, cold-start, eviction.
9. **Object-store-backed indexes** - S3-backed indexes, lazy loading, serverless cold starts.
10. **Compaction & space amplification** - reclaiming deleted/fragmented storage.

### 24.1.4.3 Multi-tenancy, namespaces & metadata

1. **Tenant-isolation models** - namespace per tenant, shared index + filter, index per tenant.
2. **Noisy-neighbor control** - resource isolation, per-tenant quotas.
3. **Metadata/payload schema** - typed fields, indexing metadata for fast filtering.
4. **Isolation × filtering cost** - how the isolation model affects filtered-search performance.
5. **Scaling many small tenants** - per-namespace overhead, index-per-tenant explosion.
6. **Security boundary** - enforcing tenant access at the query layer (links to 24.9.3).
7. **Per-tenant configuration** - different metrics/dims/models per namespace.
8. **Cross-tenant search** - when allowed, and governance.
9. **Metadata cardinality** - high-cardinality fields and filter-index cost.

### 24.1.4.4 Operations: backup, scaling, consistency

1. **Backup & restore** - snapshotting a live index, consistency, restore time.
2. **Consistency models** - eventual vs strong; read-after-write for upserts.
3. **Horizontal vs vertical scaling** - adding nodes/replicas vs bigger machines.
4. **Autoscaling** - scaling on QPS/memory; cold-start cost of new replicas.
5. **Upgrades** - rolling upgrades, index-format migration, zero downtime.
6. **Monitoring & alerting** - latency, recall proxies, memory, index health.
7. **Disaster recovery** - multi-region, RPO/RTO, replication.
8. **Capacity planning** - vector-growth projection, memory/cost forecasting.
9. **Index vs source-of-record consistency** - reconciliation, drift between vector store and primary DB.
10. **SLA/SLO** - availability and latency targets, error budgets.

---

<!-- ===== 24.2 - 24.9: MECE placeholders, to be fleshed next ===== -->

# 24.2 Embeddings & Representation

## 24.2.1 Embedding Models

### 24.2.1.1 Model families & selection (dense, sparse, multi-vector, instruction-tuned)

1. **Dense bi-encoders** - one vector per text, dual-encoder architecture, the dominant default for RAG.
2. **Sparse learned embeddings** - SPLADE-style learned term weights, vocabulary-dimension sparse vectors blending lexical and semantic signal.
3. **Multi-vector / late interaction** - ColBERT per-token vectors, MaxSim scoring, accuracy gain vs storage cost.
4. **Cross-encoders vs bi-encoders** - why a cross-encoder produces no standalone indexable embedding; its place is reranking (links to 24.5.1).
5. **Instruction-tuned embeddings** - E5/Instructor/BGE prefixes (`query:` / `passage:`) and asymmetric query/doc encoding.
6. **Symmetric vs asymmetric tasks** - STS/dedup (symmetric) vs query→document retrieval (asymmetric), and matching the model to the task.
7. **Size vs quality vs latency** - small fast encoders vs large accurate ones; throughput when indexing large corpora.
8. **Context length** - max input tokens of the embedding model, truncation, long-document handling.
9. **Open vs proprietary** - OpenAI/Cohere/Voyage APIs vs open models (BGE, E5, GTE, Nomic): cost, privacy, control.
10. **Domain fit** - general vs domain-specific encoders (code, biomedical, legal).
11. **Output dimensionality** - typical 384/768/1024/1536/3072 and its storage/search impact (links to 24.2.1.2).
12. **MTEB-driven selection** - using the leaderboard wisely, task-category relevance, benchmark overfitting (links to 24.2.3.1).
13. **Pooling baked into the model** - CLS vs mean pooling as prescribed by the model (links to 24.2.2.2).
14. **Licensing & deployment** - model license, on-prem vs API, data residency.
15. **Decoder-based embedding models** - LLM2Vec / gte-Qwen style, last-token pooling, quality vs cost.
16. **Code & multimodal encoders** - code-specific embeddings and CLIP-style image/text models (links to 28).

### 24.2.1.2 Dimensionality & Matryoshka representations

1. **Dimensionality vs cost** - memory and distance-compute scale linearly in `d`.
2. **Higher dim ≠ better** - diminishing returns, noise, and over-parameterized spaces.
3. **Matryoshka Representation Learning (MRL)** - nested embeddings where leading-dimension prefixes are themselves valid vectors.
4. **Truncating MRL embeddings** - cheap search on the first `k` dims, full dims for rerank.
5. **Adaptive retrieval** - coarse search on truncated dims then refine on full (links to 24.1 rerank).
6. **Post-hoc reduction (PCA)** - reducing non-MRL embeddings and the recall impact.
7. **Intrinsic vs ambient dimensionality** - the effective rank of the embedding space.
8. **Storage math** - `N × d × bytes` driving RAM and cost at scale.
9. **Dimension × metric** - re-normalizing after truncation so cosine/dot stay valid.
10. **Use-case-driven dimension choice** - small corpus vs billion-scale tradeoffs.
11. **Variable-dimension APIs** - provider `dimensions` parameters and the MRL mechanism underneath.
12. **Dimensionality reduction vs quantization** - two distinct memory levers and how they combine (links to 24.1.1.3).

### 24.2.1.3 Domain adaptation & fine-tuning embeddings

1. **When to fine-tune** - domain gap, jargon, and a retrieval-quality plateau on general models.
2. **Contrastive fine-tuning** - positive/negative pairs, in-batch negatives, hard negatives.
3. **Hard-negative mining** - surfacing tough negatives (often from the index itself) to sharpen the model.
4. **Training-data construction** - query-document pairs, LLM-generated synthetic queries, labeled relevance.
5. **Loss functions** - InfoNCE/contrastive, triplet, multiple-negatives ranking loss.
6. **Catastrophic forgetting** - narrowing general capability while specializing; data mixing.
7. **Unsupervised domain adaptation** - GPL-style synthetic generation when no labels exist.
8. **Evaluation of fine-tuned embeddings** - held-out retrieval metrics vs the base model.
9. **Re-embedding cost** - full corpus re-embed + reindex after fine-tuning (links to 24.1.2.3).
10. **PEFT for embeddings** - LoRA/adapters for parameter-efficient embedding tuning.
11. **Distillation** - distilling a cross-encoder's relevance signal into a bi-encoder.
12. **Overfitting discipline** - small domain sets overfitting; validation hygiene.
13. **Maintaining query/doc conventions** - keeping prefix/instruction symmetry through fine-tuning.

### 24.2.1.4 Multilingual & cross-lingual embeddings

1. **Multilingual models** - a shared space across languages (LaBSE, multilingual-E5).
2. **Cross-lingual retrieval** - query and documents in different languages mapped to one space.
3. **Language imbalance** - high- vs low-resource quality gaps.
4. **Tokenization across scripts** - vocabulary coverage and token inflation for non-Latin scripts (links to 17).
5. **Code-switching** - mixed-language text within a chunk.
6. **Translate-then-embed vs native multilingual** - pipeline tradeoffs.
7. **Cross-language evaluation** - MIRACL and per-language retrieval metrics.
8. **Alignment quality** - whether semantically equal sentences across languages land close.
9. **Per-language preprocessing** - script-specific normalization.
10. **Domain + language double gap** - low-resource domain *and* language compounding difficulty.

## 24.2.2 Generation Pipeline

### 24.2.2.1 Batching, throughput & cost

1. **Batch embedding** - batching texts to saturate the GPU; choosing batch size.
2. **Throughput vs latency** - bulk indexing (throughput-bound) vs query embedding (latency-bound).
3. **Padding & length bucketing** - padding waste, sorting by length to cut wasted compute.
4. **API rate limits & cost** - provider token/throughput limits and per-million-token pricing.
5. **GPU vs CPU embedding** - when CPU suffices vs GPU at scale.
6. **Async/parallel embedding** - concurrent requests, backpressure, retries.
7. **Cost modeling** - embedding cost to index N docs and to re-embed.
8. **Incremental embedding** - embedding new documents as they arrive.
9. **Mixed-precision inference** - fp16/int8 embedding inference for speed.
10. **Failure handling** - partial-batch failures, idempotency, dead-letter for failed docs.
11. **Truncation policy** - handling inputs longer than model context at embed time.

### 24.2.2.2 Pooling & normalization

1. **Pooling strategies** - CLS vs mean vs max pooling, and the model-prescribed choice.
2. **Masked mean pooling** - correctly excluding padding tokens from the mean.
3. **L2 normalization** - when/why, making cosine ≡ dot (links to 24.1.3.2).
4. **Pooling-mismatch bugs** - using a different pooling than training, causing silent quality loss.
5. **Last-token pooling** - for decoder-based embedding models.
6. **Weighted pooling** - token-importance weighting schemes.
7. **Index/query consistency** - identical normalization at both index and query time.
8. **Chunk→document aggregation** - pooling chunk embeddings into a document vector (links to 24.3).
9. **Instruction-token handling** - ensuring prefix tokens don't distort the pooled vector.

### 24.2.2.3 Versioning & re-embedding

1. **Model versioning** - tagging every vector with model + version.
2. **Re-embedding migration** - full re-embed when the model changes (links to 24.1.2.3).
3. **Mixed-version hazard** - never comparing vectors from different models/dimensions.
4. **Dual-index migration** - new-model index built alongside the old, then cutover.
5. **Backfill strategy** - incrementally re-embedding historical data.
6. **Reproducibility** - pinning model versions, deterministic embedding.
7. **Provider deprecation** - API model retirement forcing migration.
8. **Version in metadata** - storing version for filtering and migration.
9. **Cost & scheduling** - planning large-corpus re-embeds.
10. **Post-migration validation** - A/B retrieval metrics before cutover.

### 24.2.2.4 Caching & deduplication

1. **Embedding cache** - caching by content hash to avoid recompute.
2. **Pre-embedding dedup** - skipping identical/near-identical texts.
3. **Cache invalidation** - on content or model change.
4. **Query-embedding cache** - caching frequent query vectors.
5. **Near-duplicate detection** - MinHash/LSH for corpus dedup (links to 24.1.1.4).
6. **Content-hash keys** - normalizing (whitespace/case) before hashing.
7. **Savings measurement** - quantifying recompute avoided.
8. **Distributed cache** - shared cache (e.g. Redis) across workers and its consistency.
9. **Chunk-level reuse** - reusing cached chunk embeddings when only part of a doc changes.

## 24.2.3 Quality & Evaluation

### 24.2.3.1 Intrinsic evaluation (MTEB & beyond)

1. **MTEB structure** - task categories (retrieval, STS, classification, clustering, reranking).
2. **Retrieval-task focus** - weighting retrieval/reranking scores for RAG selection.
3. **Benchmark overfitting** - models tuned to MTEB and the generalization caveat.
4. **Custom eval sets** - building a retrieval eval over your own corpus.
5. **Alignment & uniformity** - embedding-space quality metrics (Wang & Isola).
6. **STS correlation** - semantic-similarity correlation as a proxy.
7. **Probing tasks** - clustering/classification probes for embedding quality.
8. **Zero-shot generalization** - BEIR for out-of-domain retrieval.
9. **Metric choice** - nDCG/recall vs accuracy by task.
10. **Quality alongside cost/latency** - evaluating throughput, not just score.

### 24.2.3.2 Drift & monitoring

1. **Embedding drift** - distribution shift in incoming data over time (links to 34).
2. **Query-vs-corpus mismatch** - queries unlike indexed content.
3. **Embedding statistics monitoring** - norms/means to catch anomalies in production.
4. **Version-mix detection** - guarding against accidental cross-version vectors.
5. **Retrieval-quality proxies** - click-through and downstream answer quality as signals.
6. **OOD/outlier detection** - flagging inputs far from the training distribution.
7. **Drift-triggered re-embedding** - deciding when drift warrants a re-embed.
8. **Shadow/canary embedding** - testing a new model on live traffic safely.

### 24.2.3.3 Anisotropy & whitening

1. **The anisotropy problem** - embeddings collapsing into a narrow cone, inflating cosine similarities.
2. **Whitening / BERT-flow** - post-processing to isotropize the space.
3. **Effect on retrieval** - anisotropy hurting discrimination; whitening gains.
4. **Mean-centering** - removing the dominant common component.
5. **Per-dimension standardization** - when it helps.
6. **Whitening tradeoffs** - what data it's fit on, generalization, recompute on drift.
7. **Modern contrastive models** - being more isotropic by design, reducing the need.
8. **Interplay with reduction** - whitening combined with PCA/dimensionality reduction.

# 24.3 Ingestion, Parsing & Chunking

## 24.3.1 Document Ingestion & Parsing

### 24.3.1.1 Format parsing (PDF/HTML/OCR)
1. PDF extraction - text layers vs scanned images, reading order, multi-column layouts.
2. OCR for scans - engines (Tesseract, cloud OCR), accuracy, error propagation downstream.
3. HTML parsing - boilerplate removal, main-content extraction, DOM-to-text.
4. Table extraction - preserving structure vs flattening to markdown tables.
5. Office formats - DOCX/PPTX/XLSX parsing quirks.
6. Encoding & charset - Unicode, mojibake, normalization.
7. Reading-order reconstruction - columns, footnotes, headers/footers.
8. Embedded objects - images, equations, code blocks inside documents.
9. Parser landscape - unstructured, PyMuPDF, pdfplumber, LlamaParse tradeoffs.
10. Error propagation - garbage text wrecking embeddings/retrieval.
11. Layout-aware parsing - vision/layout models for hard PDFs (links to 24.3.1.2, 28).
12. Parse cost/latency - OCR/LLM-parsing cost at corpus scale.

### 24.3.1.2 Layout & structure extraction
1. Structure detection - headings, sections, lists, tables as retrieval units.
2. Hierarchy reconstruction - section tree for hierarchical chunking (links to 24.3.2.4).
3. Layout models - LayoutLM/document-AI for structure.
4. Structured intermediate - converting docs to clean markdown/structured form.
5. Table/figure handling - captions, table-to-text, figure descriptions.
6. Code/equation blocks - keeping intact as units.
7. Metadata from structure - section titles as chunk metadata.
8. Position retention - page numbers for citation (links to 24.6.2.2).
9. Structure-aware vs flat - quality impact of preserving structure.
10. Cross-document structure - collections and cross-references.

### 24.3.1.3 Metadata extraction & enrichment
1. Source metadata - author, date, title, URL, permissions.
2. Entities/keywords - NER and keyword extraction for filtering.
3. LLM-generated metadata - summaries, topics, questions-answered per chunk.
4. Timestamps & freshness - recency for ranking/filtering (links to 24.9.2.1).
5. Access-control tags - owner/role tags for per-user filtering (links to 24.9.3.1, 24.1.4.3).
6. Metadata schema - typed, indexable fields for filtered search (links to 24.1.3.3).
7. Enrichment cost - LLM enrichment cost vs retrieval gain.
8. Routing metadata - source/type tags for query routing (links to 24.4.2.1).
9. Quality/confidence scores - flagging low-quality parsed chunks.
10. Provenance - chunk→document→source lineage.

## 24.3.2 Chunking Strategies

### 24.3.2.1 Fixed-size & overlap
1. Sizing units - token vs character vs word, tokenizer alignment (links to 17).
2. Overlap/stride - preventing boundary context loss; overlap ratio.
3. Boundary artifacts - sentences cut mid-thought hurting embeddings.
4. Chunk size vs generation window - fitting retrieved chunks (links to 24.6.1.2).
5. Recursive character splitting - separator hierarchy (paragraph→line→word).
6. Overlap cost - duplicated storage and retrieval redundancy.
7. Tokenizer-aware splitting - matching the embedding model's tokenizer.
8. Stable chunk IDs - determinism across re-ingest.
9. Empirical tuning - sweeping chunk size against retrieval metrics.

### 24.3.2.2 Semantic & structure-aware
1. Semantic chunking - splitting at embedding-similarity drops.
2. Structure-aware - chunking on headings/sections (links to 24.3.1.2).
3. Proposition/sentence chunking - atomic-fact units.
4. Cost - extra embedding passes at ingest.
5. Quality vs fixed-size - when semantic chunking actually helps.
6. Layout-driven units - tables/code/lists as whole chunks.
7. Domain rules - legal clauses, code functions, dialogue turns.
8. Over/under-chunking - too small loses context, too big dilutes relevance.
9. Evaluation - measuring strategy via retrieval quality.

### 24.3.2.3 Size vs granularity tradeoffs
1. Granularity vs context - small chunks precise but fragmentary.
2. Embedding dilution - large chunks averaging multiple topics.
3. Size effect on precision/recall - retrieval-metric impact.
4. Generation context budget - chunk count×size vs window (links to 24.6.1.2).
5. Multi-granularity indexing - indexing at several sizes.
6. Small-to-big / sentence-window - retrieve small, expand context.
7. Cost - chunk count driving index size and embedding cost.
8. Query-dependent granularity - different queries, different sizes.

### 24.3.2.4 Parent-child / hierarchical
1. Parent-child - index small children, return larger parents.
2. Hierarchical summaries - RAPTOR-style summary tree over chunks.
3. Auto-merging - merging adjacent retrieved children.
4. Multi-level retrieval - search summaries then drill to leaves.
5. Sentence-window retrieval - retrieve sentence, expand window.
6. Hierarchy storage - linking children↔parents in metadata.
7. Summary-tree cost - LLM cost to build RAPTOR layers.
8. When it helps - long documents, multi-hop (links to 24.7.2.1).
9. Updating hierarchies - re-summarizing on document change.

## 24.3.3 Corpus Management

### 24.3.3.1 Deduplication
1. Exact dedup - content hashing (links to 24.2.2.4).
2. Near-duplicate dedup - MinHash/SimHash/LSH (links to 24.1.1.4).
3. Why it matters - duplicates skewing retrieval and wasting context.
4. Cross-source duplicates - same content from multiple sources.
5. Versioned duplicates - keep latest, drop stale.
6. Threshold tuning - similarity cutoff for "duplicate".
7. Chunk vs doc level - dedup granularity.
8. Diversity impact - over-dedup removing legitimately similar content (links to 24.5.2.2).

### 24.3.3.2 Incremental updates & freshness
1. Incremental ingestion - add/update without full rebuild (links to 24.1.2.2).
2. Change detection - hashing/timestamps for changed docs.
3. Upsert semantics - replacing an updated doc's chunks, orphan cleanup.
4. Freshness SLA - source-change-to-searchable time (links to 24.9.2.1).
5. Deletion propagation - removing chunks when a source is deleted.
6. Streaming ingestion - real-time pipelines, queues.
7. Consistency - index vs source-of-record (links to 24.1.4.4).
8. Recency ranking - boosting fresh content.
9. Batch vs streaming - latency vs efficiency.

### 24.3.3.3 Multi-source & access-scoped corpora
1. Heterogeneous sources - docs, wikis, tickets, code, DBs.
2. Per-source preprocessing - different parsers/chunking per type.
3. Source metadata & routing - tagging for routed retrieval (links to 24.4.2.1).
4. Access-scoped corpora - per-user/role visibility (links to 24.9.3.1).
5. Source weighting - trusting some sources more in ranking.
6. Multi-tenant corpora - tenant isolation (links to 24.1.4.3).
7. Differing freshness - varied update cadences.
8. Conflicting information - same fact differing across sources.
9. Attribution - citing the correct source (links to 24.6.2.2).

# 24.4 Query Understanding & Transformation

## 24.4.1 Query Rewriting & Expansion

### 24.4.1.1 Rewriting & normalization
1. Query normalization - casing, spelling, abbreviation expansion.
2. Conversational rewriting - resolving pronouns/context from history (links to 24.7.3.2).
3. Spelling correction - typo handling before retrieval.
4. Acronym/synonym expansion - domain term normalization.
5. Keyword extraction - terms for sparse/hybrid search (links to 24.1.3.3).
6. LLM rewriting - rewrite-retrieve-read pattern.
7. Rewriting cost/latency - extra LLM call in the path.
8. Over-rewriting risk - changing intent, hurting recall.
9. Multilingual queries - translate/normalize (links to 24.2.1.4).

### 24.4.1.2 Expansion & multi-query
1. Query expansion - adding related terms/synonyms.
2. Multi-query - multiple paraphrases, union of results.
3. Pseudo-relevance feedback - expanding from top initial results.
4. RAG-Fusion - multi-query + reciprocal rank fusion (links to 24.5.2.1).
5. Step-back prompting - generalizing for broader retrieval.
6. Cost - N queries × retrieval cost.
7. Result aggregation - dedup/merge across variants (links to 24.5.2).
8. Help vs hurt - recall gain vs precision loss.

### 24.4.1.3 HyDE
1. HyDE concept - generate a hypothetical answer, embed it, retrieve by it.
2. Why it works - answer-space closer to documents than question-space.
3. Hallucination risk - fabricated hypotheticals misleading retrieval.
4. Cost - extra generation per query.
5. When it helps - zero-shot/domain-mismatch retrieval.
6. Combining with real query - averaging hypothetical + real embeddings.
7. Multiple hypotheticals - generate several, average.
8. Failure modes - niche queries the LLM can't answer plausibly.

## 24.4.2 Query Routing & Decomposition

### 24.4.2.1 Routing to sources/indexes
1. Query routing - directing to the right index/source (links to 24.3.3.3).
2. Routing methods - classifier, similarity to source descriptions, LLM router.
3. Multi-index federation - query and merge across indexes.
4. Filter routing - mapping query to metadata filters (links to 24.1.3.3).
5. Tool/datasource selection - agentic routing (links to 24.7.2.3, 25).
6. Routing errors - misrouted queries missing content.
7. Cost vs accuracy - LLM router vs cheap classifier.
8. Fallback - broad search when routing is uncertain.

### 24.4.2.2 Multi-hop decomposition
1. Decomposition - breaking complex questions into sub-questions.
2. Iterative retrieval - retrieve, reason, retrieve again (links to 24.7.2.1).
3. Sub-answer composition - combining sub-results.
4. Inter-hop dependency - later sub-queries depending on earlier answers.
5. Cost/latency - multiple sequential rounds.
6. Error accumulation - early wrong hop derailing the chain.
7. Termination - deciding when enough hops are done.
8. Decomposition quality - LLM splitting accuracy.

### 24.4.2.3 Intent classification & filtering
1. Intent detection - retrieval-needed vs chit-chat vs tool-use.
2. Skipping retrieval - answering directly to save cost (links to 24.7.2.2).
3. Query-type classification - factual/navigational/exploratory.
4. Intent→filters - time/source/type filters from intent.
5. Safety pre-checks - blocking disallowed queries (links to 27).
6. Out-of-scope detection - corpus can't answer (links to 24.6.2.3).
7. Classifier vs LLM - cost/accuracy tradeoff.
8. Multi-intent queries - compound intents.

# 24.5 Reranking & Result Fusion

## 24.5.1 Rerankers

### 24.5.1.1 Cross-encoder rerankers
1. Cross-encoder mechanics - joint query-doc encoding, full attention, no precompute (links to 24.2.1.1).
2. Retrieve-then-rerank - cheap recall then precise reranking.
3. Models - MiniLM/BGE-reranker/Cohere Rerank.
4. Candidates to rerank - how many to pass; cost vs quality.
5. Quality gain - retrieval recall@k vs post-rerank precision.
6. Latency - per-pair scoring, batching.
7. Score calibration - thresholds for filtering.
8. Training rerankers - relevance labels, hard negatives (links to 24.2.1.3).
9. Truncation - long docs cut for the cross-encoder.

### 24.5.1.2 LLM-based reranking
1. Listwise LLM reranking - prompting an LLM to order candidates.
2. Pointwise/pairwise/listwise - schemes and cost.
3. RankGPT - sliding-window listwise ranking.
4. Relevance scoring - graded/binary via LLM.
5. Cost/latency - expensive vs cross-encoders.
6. Position bias - favoring earlier-listed candidates.
7. Non-determinism - consistency across runs.
8. When worth it - high-value queries, complex relevance.

### 24.5.1.3 Latency/cost tradeoffs
1. Stage budget - retrieval vs rerank latency split.
2. Candidate-count tuning - k for rerank vs final n.
3. Cascade reranking - cheap then expensive stages.
4. Score caching - repeated query-doc pairs.
5. Batching & hardware - GPU batching of cross-encoders.
6. Skipping rerank - when retrieval is confident enough.
7. Cost modeling - rerank cost per query at scale.
8. Quality/latency Pareto - picking the operating point.

## 24.5.2 Fusion & Selection

### 24.5.2.1 Hybrid fusion (RRF, weighted)
1. Reciprocal Rank Fusion - rank-based, score-scale-agnostic merging.
2. Weighted score fusion - combining normalized dense+sparse (links to 24.1.3.2).
3. Score normalization - making heterogeneous scores comparable.
4. Dense+sparse hybrid - semantic+lexical complementarity (links to 24.1.3.3).
5. Tuning fusion weights - per-domain weighting.
6. Multi-retriever fusion - merging retrievers/queries (links to 24.4.1.2).
7. RRF k-parameter - the smoothing constant.
8. When hybrid wins - OOV terms, exact matches.

### 24.5.2.2 Diversity & MMR
1. Maximal Marginal Relevance - balancing relevance and novelty.
2. Result redundancy - near-duplicate chunks wasting context (links to 24.3.3.1).
3. Lambda tuning - relevance vs diversity.
4. Coverage - representing multiple facets/sources.
5. Cluster-based diversity - selecting from distinct clusters.
6. Diversity vs precision - over-diversifying hurting top relevance.
7. Source diversity - spreading across sources (links to 24.3.3.3).

### 24.5.2.3 Dedup & context packing
1. Result dedup - removing overlapping chunks before generation.
2. Context packing - selecting chunks that fit the window (links to 24.6.1.2).
3. Packed-context order - positioning by relevance (links to 24.6.1.3).
4. Adjacent-chunk merging - auto-merge / parent expansion (links to 24.3.2.4).
5. Token budgeting - max relevant content in context.
6. Pre-pack compression - summarizing chunks to fit (links to 24.6.1.2).
7. Threshold filtering - dropping low-score chunks.
8. Retaining IDs - for citation/attribution (links to 24.6.2.2).

# 24.6 Context Assembly & Generation

## 24.6.1 Context Construction

### 24.6.1.1 Templating & ordering
1. Template design - instruction + context + query structure.
2. Message placement - system vs user, where context goes.
3. Context delimiters - separating chunks, marking sources.
4. Grounding instructions - "answer only from context" framing (links to 24.6.2.1).
5. Few-shot examples - format/grounding demonstrations.
6. Metadata in context - source/date per chunk.
7. Chunk ordering - by relevance/recency/source.
8. Injection resistance - template robustness (links to 24.9.3.2).
9. Chat-history inclusion - multi-turn templating (links to 24.7.3.2).

### 24.6.1.2 Window budgeting & compression
1. Window budget - tokens for instruction/context/history/output.
2. Chunk count×size - fitting within the window.
3. Context compression - LLMLingua/summarization to shrink chunks.
4. Extractive vs abstractive - selecting vs rewriting.
5. Long-context cost - token cost and latency scaling.
6. Truncation strategy - what to drop when over budget.
7. Long-context vs retrieval - big windows vs RAG (links to 24.7.3.1).
8. Rerank-to-fit - only top chunks (links to 24.5).
9. Dynamic budgeting - query-dependent context size.

### 24.6.1.3 Lost-in-the-middle & positioning
1. Lost-in-the-middle - LLMs attending less to mid-context content.
2. Positioning relevant chunks - best chunks at start/end.
3. Reordering - relevance-based positioning.
4. Length vs degradation - longer context hurting detail recall.
5. Per-position recall tests - measuring empirically.
6. Chunk count vs noise - too many distracting the model.
7. Key-info repetition - restating critical context.

## 24.6.2 Grounded Generation

### 24.6.2.1 Grounding & faithfulness
1. Grounding constraint - answer only from retrieved context.
2. Faithfulness vs parametric knowledge - model overriding context.
3. Hallucination despite context - fabricating beyond sources (links to 24.8.2.1).
4. Grounding techniques - quote-then-answer, extract-then-generate.
5. Conflicting context - contradictory chunks (links to 24.3.3.3).
6. Insufficient context - admitting uncertainty (links to 24.6.2.3).
7. Span grounding - tying claims to text.
8. Faithfulness-fluency tradeoff - strict grounding hurting naturalness.

### 24.6.2.2 Citation & attribution
1. Inline citations - linking claims to source chunks.
2. Attribution methods - prompted vs post-hoc attribution.
3. Citation verification - checking the cited source supports the claim.
4. Span-level attribution - sentence/claim to passage.
5. Citation metadata - page/URL (links to 24.3.1.3).
6. Hallucinated citations - fake/mismatched references.
7. Citation UX - surfacing sources to users.
8. Evaluating attribution - attribution precision/recall (links to 24.8.2).

### 24.6.2.3 No-answer / insufficient context
1. Abstention - "I don't know" when context lacks the answer.
2. Detecting insufficiency - low scores / no relevant chunks.
3. Threshold fallback - no-answer below relevance threshold.
4. Out-of-scope queries - corpus can't answer (links to 24.4.2.3).
5. Over- vs under-abstention - calibration.
6. Fallback behaviors - clarify, web search, escalate.
7. Reducing false confidence - uncertainty expression.
8. Evaluating abstention - measuring correct no-answer.

# 24.7 Advanced RAG Architectures

## 24.7.1 Structured & Graph RAG

### 24.7.1.1 GraphRAG & knowledge graphs
1. GraphRAG concept - building an entity/relation graph from the corpus.
2. Entity/relation extraction - LLM-built knowledge graph (links to 24.3.1.3).
3. Community summaries - hierarchical summaries (Microsoft GraphRAG).
4. Global vs local questions - graph for holistic/multi-doc queries.
5. Graph-traversal retrieval - multi-hop over relations (links to 24.7.2.1).
6. Build cost - LLM cost to extract a graph at scale.
7. Graph+vector hybrid - combining KG and embeddings.
8. Graph updates - incremental maintenance.
9. When it helps - connecting dispersed facts.

### 24.7.1.2 Structured/SQL hybrid retrieval
1. Text-to-SQL - querying structured DBs from NL.
2. Structured+unstructured hybrid - SQL results plus vector retrieval.
3. Schema linking - mapping query terms to tables/columns.
4. Filters as structured constraints - metadata filtering (links to 24.1.3.3).
5. Tool-based DB access - agentic SQL (links to 24.7.2.3).
6. SQL validation - safety and correctness.
7. Aggregation queries - counts/sums vectors can't do.
8. Numeric/temporal reasoning - structured facts vectors miss.

## 24.7.2 Iterative & Agentic RAG

### 24.7.2.1 Multi-hop & iterative
1. Iterative retrieval - retrieve→reason→retrieve loops (links to 24.4.2.2).
2. Interleaved CoT (IRCoT) - reasoning interleaved with retrieval.
3. Follow-up query generation - from intermediate reasoning.
4. Termination criteria - when to stop iterating.
5. Error accumulation - compounding mistakes across hops.
6. Cost/latency - multiple LLM+retrieval rounds.
7. Multi-hop benchmarks - HotpotQA-style evaluation.
8. State across hops - tracking accumulated evidence.

### 24.7.2.2 Self-RAG
1. Self-RAG concept - model decides when to retrieve and critiques results.
2. Reflection tokens - retrieve/relevance/support signals.
3. Adaptive retrieval - retrieve only when needed (cost, links to 24.4.2.3).
4. Self-critique - assessing whether output is supported.
5. CRAG - evaluating retrieval quality, web fallback.
6. Training - fine-tuning for self-reflection.
7. Gains vs complexity - when worth it.

### 24.7.2.3 Agentic / tool-augmented
1. Agentic RAG - agent orchestrating retrieval as a tool (links to 25).
2. Tool selection - retrieval vs web vs calculator vs API (links to 24.4.2.1).
3. Multi-step planning - agent decomposition.
4. ReAct - reasoning + acting with retrieval.
5. Memory integration - agent memory of prior retrievals (links to 24.7.3.2).
6. Multi-agent retrieval - specialized retriever agents.
7. Reliability - agent-loop failure modes.
8. Guardrails - preventing runaway retrieval loops (links to 27).

## 24.7.3 Long-Context & Memory

### 24.7.3.1 Long-context vs retrieval
1. Long-context models - fitting whole docs/corpus in the window.
2. RAG vs long-context - cost, latency, accuracy tradeoffs.
3. Long-context lost-in-the-middle - recall degradation (links to 24.6.1.3).
4. Long-context cost - attention cost, token pricing.
5. Hybrid - retrieval prefilter then long-context generation.
6. Context caching - prompt caching for repeated contexts (links to 24.9.1.2).
7. When long-context replaces RAG - small/static corpora.
8. Needle-in-haystack - long-context retrieval eval.

### 24.7.3.2 Conversational memory & history retrieval
1. History management - including prior turns (links to 24.6.1.1).
2. History summarization - compressing long conversations.
3. Memory retrieval - retrieving relevant past turns/facts.
4. History-based rewriting - resolving references (links to 24.4.1.1).
5. Long- vs short-term memory - session vs persistent.
6. Memory stores - vector store of conversation memory.
7. Stale/contradictory memory - handling outdated facts.
8. Memory privacy - per-user isolation (links to 24.9.3).

# 24.8 Evaluation & Observability

## 24.8.1 Retrieval Evaluation

### 24.8.1.1 Retrieval metrics (recall@k, MRR, nDCG)
1. Recall@k / hit rate - relevant docs retrieved (links to 24.1.3.1).
2. Precision@k - relevance of the retrieved set.
3. MRR - rank of the first relevant result.
4. nDCG - graded relevance with position discounting.
5. MAP - mean average precision.
6. Context precision/recall - RAGAS retrieval metrics.
7. Choosing k - evaluating at the downstream k.
8. Metric limits - proxy vs final answer quality.

### 24.8.1.2 Ground-truth & labeling
1. Eval-set construction - query-relevant-doc pairs.
2. Human labeling - relevance annotation guidelines.
3. LLM-generated eval sets - synthetic queries from docs.
4. Golden datasets - curated and maintained.
5. Labeling cost - sampling strategies.
6. Annotator agreement - inter-rater reliability.
7. Eval-set drift - staying representative (links to 24.2.3.2).
8. Graded vs binary - label granularity.

## 24.8.2 End-to-End Evaluation

### 24.8.2.1 Faithfulness & hallucination
1. Faithfulness metric - claims supported by context (links to 24.6.2.1).
2. Hallucination detection - unsupported/fabricated claims.
3. NLI-based checks - entailment between answer and context.
4. Claim decomposition - verifying each atomic claim.
5. LLM-as-judge faithfulness - judge-model prompting.
6. Citation-grounded checks - verifying cited support (links to 24.6.2.2).
7. Faithful vs correct - supported-but-wrong, right-but-ungrounded.

### 24.8.2.2 Answer relevance/correctness (RAGAS, LLM-as-judge)
1. Answer relevance - addresses the question.
2. Answer correctness - factual accuracy vs reference.
3. RAGAS suite - the metric framework (links to 24.8.1.1).
4. LLM-as-judge - rubrics, calibration (links to 26).
5. Judge biases - position/verbosity/self-preference.
6. Reference-based vs reference-free - with/without gold answers.
7. Pairwise vs pointwise - comparison vs scoring.
8. Human correlation - validating judges against humans.

### 24.8.2.3 Component vs end-to-end attribution
1. Isolating failure - retrieval vs generation fault.
2. Component metrics - retrieval and generation separately.
3. End-to-end metrics - final answer quality.
4. Ablation - swapping components to attribute gains.
5. Error taxonomy - categorizing failure types.
6. Counterfactual eval - perfect-retrieval upper bound.
7. Debugging workflow - tracing a bad answer (links to 24.8.3.1).

## 24.8.3 Observability

### 24.8.3.1 Tracing & logging
1. Pipeline tracing - query→retrieval→rerank→generation spans.
2. Logging retrieved chunks - debugging/audit.
3. Tools - LangSmith/Phoenix/Langfuse (links to 26).
4. Latency breakdown - per-stage timing (links to 24.9.1.1).
5. Token/cost logging - per-request cost.
6. Failure reproduction - capturing full request state.
7. PII in logs - redaction (links to 24.9.3.3).

### 24.8.3.2 Online monitoring & feedback loops
1. Production quality monitoring - live answer-quality proxies.
2. User feedback - thumbs/ratings capture.
3. Implicit signals - click-through, follow-ups, abandonment.
4. Drift detection - query/corpus drift (links to 24.2.3.2).
5. A/B testing changes - online experiments (links to 38).
6. Alerting - latency/quality/cost regressions.
7. Feedback→improvement loop - refining retrieval/data from signals.
8. Continuous eval - sampling live traffic for offline scoring.

# 24.9 Production: Cost, Latency, Freshness & Security

## 24.9.1 Performance & Cost

### 24.9.1.1 Latency budgeting
1. End-to-end budget - splitting across embed/search/rerank/generate.
2. Generation bottleneck - LLM latency dominating (links to 22, 23).
3. Streaming - TTFT vs total latency.
4. Stage parallelization - concurrent retrieval/rerank.
5. Dropping stages - cutting rerank to save latency (links to 24.5.1.3).
6. Tail latency - p99, straggler shards (links to 24.1.3.4).
7. Network overhead - vector-DB round-trips, serialization.
8. SLA targets - per-use-case latency goals.

### 24.9.1.2 Caching (embedding/retrieval/generation)
1. Embedding cache - query/content (links to 24.2.2.4).
2. Retrieval cache - repeated-query results.
3. Semantic/answer cache - caching answers for similar queries.
4. Prompt caching - provider context caching (links to 24.7.3.1).
5. Invalidation - on corpus/model change.
6. Semantic-cache risk - serving stale/wrong answers.
7. Hit-rate vs freshness - tradeoff.
8. Cost savings - measuring cache impact.

### 24.9.1.3 Cost & token economics
1. Cost breakdown - embedding + storage + retrieval + generation.
2. Token economics - context size driving generation cost (links to 24.6.1.2).
3. Model selection - small models where adequate.
4. Context reduction - compression/rerank to cut tokens (links to 24.5).
5. Storage cost at scale - N-vector cost (links to 24.1.4.2).
6. Caching for cost - (links to 24.9.1.2).
7. Cost monitoring - per-query/per-tenant tracking.
8. Cost/quality tradeoff - operating-point selection.

## 24.9.2 Freshness & Scale

### 24.9.2.1 Incremental indexing & freshness
1. Freshness pipeline - source-change→searchable latency (links to 24.3.3.2).
2. Incremental updates - (links to 24.1.2.2).
3. Streaming ingestion - real-time via queues.
4. Freshness SLA - defining/meeting it.
5. Recency ranking - boosting fresh content.
6. Stale detection - TTL/expiry.
7. Consistency - index vs source (links to 24.1.4.4).
8. Cost of freshness - update frequency vs overhead.

### 24.9.2.2 Scaling to large corpora & high QPS
1. Sharding/replication - (links to 24.1.3.4).
2. Billion-scale indexing - DiskANN/IVF-PQ (links to 24.1.1).
3. QPS scaling - replicas, load balancing.
4. Autoscaling - (links to 24.1.4.4).
5. Memory vs cost at scale - quantization tradeoffs (links to 24.1.1.3).
6. Batch vs online - bulk-indexing throughput.
7. Multi-region - latency/availability.
8. Capacity planning - growth projection.

## 24.9.3 Security & Governance

### 24.9.3.1 Access control & per-user filtering
1. Per-user/role visibility - filtering by permissions (links to 24.3.1.3, 24.1.4.3).
2. Filtering vs separate indexes - security models.
3. ACL pre- vs post-filter - never leak via post-filter ranking.
4. Document→chunk permissions - propagating doc permissions.
5. Attribute-level security - metadata-based access (links to 24.1.3.3).
6. Multi-tenant isolation - (links to 24.1.4.3).
7. Audit & compliance - access logging.
8. Permission changes - propagating revocations to the index.

### 24.9.3.2 Prompt injection via retrieved content
1. Indirect prompt injection - malicious instructions inside retrieved docs.
2. Attack surface - untrusted corpus content reaching the prompt (links to 27).
3. Mitigations - delimiting/quarantining context, instruction hierarchy.
4. Content sanitization - stripping injected instructions.
5. Data poisoning - adversarial docs in the corpus.
6. Detection - flagging suspicious retrieved content.
7. Trust boundaries - retrieved text as data, not instructions.
8. Tool-use risk - injection triggering unsafe actions (links to 24.7.2.3).

### 24.9.3.3 PII, governance & cache poisoning
1. PII handling - detection/redaction in corpus and logs (links to 24.8.3.1).
2. Data governance - retention, right-to-be-forgotten, deletion propagation.
3. Compliance - GDPR/HIPAA constraints.
4. Cache poisoning - wrong/malicious answers persisting in semantic cache (links to 24.9.1.2).
5. Sensitive-data leakage - via embeddings or answers.
6. Embedding inversion - reconstructing text from vectors.
7. Audit trails - governance logging.
8. Data residency - where vectors/content are stored.
