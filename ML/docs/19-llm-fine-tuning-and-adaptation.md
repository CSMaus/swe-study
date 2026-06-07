# 19. LLM Fine-Tuning & Adaptation

> Hierarchy: `19` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 19.1 Full & Parameter-Efficient Tuning - 19.1.1 Full Fine-Tuning · 19.1.2 PEFT
- 19.2 Tuning Workflows - 19.2.1 Instruction Tuning · 19.2.2 Practical Tuning

---

# 19.1 Full & Parameter-Efficient Tuning

## 19.1.1 Full Fine-Tuning

### 19.1.1.1 Full FT mechanics & cost
1. Updating all weights.
2. Memory - optimizer states (Adam ~2×), gradients, activations.
3. Compute/data requirements.
4. Distributed full FT (links to 37).
5. Checkpoint size & management.

### 19.1.1.2 Catastrophic forgetting
1. Losing general capability while specializing.
2. Data mixing to retain.
3. Rehearsal/replay.
4. Measuring forgetting.
5. LoRA mitigating forgetting (links to 19.1.2.1).

## 19.1.2 PEFT

### 19.1.2.1 LoRA & QLoRA
1. LoRA - low-rank update matrices, base frozen.
2. Rank/alpha - capacity vs trainable params.
3. Memory savings - few trainable params.
4. QLoRA - 4-bit base + LoRA, NF4, double quantization.
5. Quality vs full FT.
6. Target modules - which layers to adapt.

### 19.1.2.2 Adapters, prefix/prompt tuning
1. Bottleneck adapters.
2. Prefix tuning - trainable prefix vectors.
3. Prompt tuning - soft prompts.
4. P-tuning v2.
5. Tradeoffs vs LoRA.

### 19.1.2.3 Merging & serving adapters
1. Merging LoRA into base weights.
2. Multi-adapter serving - per-request swapping (links to 23).
3. Adapter composition.
4. Model merging - task arithmetic, SLERP, TIES.

# 19.2 Tuning Workflows

## 19.2.1 Instruction Tuning

### 19.2.1.1 SFT & instruction data
1. Supervised fine-tuning on instruction-response pairs.
2. Instruction-tuning datasets.
3. Chat templating & loss masking (loss on responses only).
4. Multi-turn formatting.
5. System-prompt training.

### 19.2.1.2 Data quality & mixing
1. Quality over quantity (LIMA).
2. Instruction diversity.
3. Synthetic generation (Self-Instruct, Evol-Instruct).
4. Mixing domains/tasks.
5. Contamination / eval leakage.

## 19.2.2 Practical Tuning

### 19.2.2.1 Hyperparameters & overfitting
1. LR, epochs, batch size for FT.
2. Overfitting on small datasets.
3. Early stopping & validation.
4. Sequence length & packing.
5. Eval during tuning.

### 19.2.2.2 When to fine-tune vs alternatives
1. FT vs prompting vs RAG decision (links to 21, 24).
2. Cost/benefit analysis.
3. FT for format/style vs knowledge.
4. Why FT doesn't reliably inject facts.
5. Combining FT + RAG.
