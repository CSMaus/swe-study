# 12. Neural Architectures

> Hierarchy: `12` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 12.1 Core Architectures - 12.1.1 Feedforward & Convolutional · 12.1.2 Sequential
- 12.2 Design - 12.2.1 Building Blocks

---

# 12.1 Core Architectures

## 12.1.1 Feedforward & Convolutional

### 12.1.1.1 MLPs
1. Fully connected layers.
2. Universal approximation (intuition).
3. Depth vs width.
4. Use cases & limits.

### 12.1.1.2 CNNs
1. Convolution & filters.
2. Pooling.
3. Parameter sharing / locality.
4. Receptive field.
5. Architectures (ResNet) (links to 29).
6. Inductive bias for images.

## 12.1.2 Sequential

### 12.1.2.1 RNN/LSTM/GRU
1. Recurrence & sequence modeling.
2. Vanishing gradients in RNNs (links to 11.1.2.2).
3. LSTM gates.
4. GRU.
5. Limits (sequential, long-range) → transformers (links to 16).

### 12.1.2.2 Attention & encoder-decoder
1. Attention motivation (links to 16.1).
2. Seq2seq encoder-decoder.
3. Attention-over-RNN → transformer transition.
4. Cross-attention (links to 16.1.1.3).

# 12.2 Design

## 12.2.1 Building Blocks

### 12.2.1.1 Residual/skip & architectural patterns
1. Residual/skip connections (links to 16.2.1.1).
2. Normalization placement.
3. Depth & gradient flow.
4. Architectural motifs.
