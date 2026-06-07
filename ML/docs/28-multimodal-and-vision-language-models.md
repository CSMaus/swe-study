# 28. Multimodal & Vision-Language Models

> Hierarchy: `28` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 28.1 Architectures & Training - 28.1.1 Multimodal Models
- 28.2 Applications & Concerns - 28.2.1 Use & Evaluation

---

# 28.1 Architectures & Training

## 28.1.1 Multimodal Models

### 28.1.1.1 Contrastive models (CLIP) & cross-modal embeddings
1. CLIP - joint image-text contrastive training.
2. Cross-modal embedding space (links to 24.2.1.1, 13).
3. Zero-shot classification.
4. Image-text retrieval.
5. Limitations - compositionality, fine detail.

### 28.1.1.2 Vision-language models (image+text → text)
1. VLM architecture - vision encoder + projector + LLM.
2. Image tokens / patch embeddings.
3. Training stages - alignment then instruction tuning.
4. Models - LLaVA, GPT-4V, Qwen-VL.
5. OCR / document understanding (links to 24.3.1.1).
6. Visual grounding.

### 28.1.1.3 Audio/video & any-to-any
1. Audio-language models (links to 30).
2. Video understanding - temporal modeling.
3. Any-to-any (text/image/audio).
4. Speech-to-speech models (links to 30).
5. Token cost of high-resolution images/video.

# 28.2 Applications & Concerns

## 28.2.1 Use & Evaluation

### 28.2.1.1 Multimodal RAG & retrieval
1. Multimodal embeddings for retrieval (links to 24.2).
2. Image/document retrieval (ColPali).
3. Cross-modal retrieval.
4. Multimodal context assembly (links to 24.6).
5. Storage cost of image embeddings.

### 28.2.1.2 Evaluation & failure modes
1. Multimodal benchmarks (MMMU, VQA).
2. Visual hallucination.
3. OCR / fine-detail errors.
4. Spatial/compositional reasoning failures.
5. Evaluation challenges.
