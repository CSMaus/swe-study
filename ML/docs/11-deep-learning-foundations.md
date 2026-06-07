# 11. Deep Learning Foundations

> Hierarchy: `11` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 11.1 Training Mechanics - 11.1.1 Forward/Backward · 11.1.2 Stabilization
- 11.2 Training Practice - 11.2.1 Optimization & Tuning

---

# 11.1 Training Mechanics

## 11.1.1 Forward/Backward

### 11.1.1.1 Backpropagation & autograd
1. Chain rule through the network (links to 01.1.2.1).
2. Computational graph.
3. Autograd / automatic differentiation.
4. Forward vs backward pass.
5. Gradient checkpointing (memory).

### 11.1.1.2 Activation functions
1. ReLU and variants (LeakyReLU, GELU).
2. Sigmoid/tanh saturation.
3. Sigmoid vs softmax (links to 16.2.3.2).
4. Choosing activations.
5. Dead neurons.

### 11.1.1.3 Weight initialization
1. Why initialization matters.
2. Xavier / He initialization.
3. Symmetry breaking.
4. Effect on convergence (links to 18.2.2.2).

## 11.1.2 Stabilization

### 11.1.2.1 Normalization (batch/layer)
1. Batch norm (train vs inference behavior).
2. Layer norm (links to 16.2.1.2).
3. Group/instance norm.
4. Why normalization helps.
5. Placement.

### 11.1.2.2 Vanishing/exploding gradients
1. Causes (depth, activations).
2. Residual connections (links to 16.2.1.1).
3. Gradient clipping.
4. Normalization mitigation.
5. RNN-specific issues (links to 12.1.2.1).

### 11.1.2.3 Regularization (dropout etc.)
1. Dropout.
2. Weight decay (links to 07.2.2.1).
3. Early stopping.
4. Data augmentation (links to 03.2.1.2).
5. Label smoothing.

# 11.2 Training Practice

## 11.2.1 Optimization & Tuning

### 11.2.1.1 DL optimizers & schedules
1. Adam/AdamW for DL (links to 07.2.1.2).
2. LR schedules / warmup (links to 07.2.1.3).
3. Batch-size effects.
4. Mixed precision (links to 37).

### 11.2.1.2 Hyperparameters & debugging training
1. LR as the key hyperparameter.
2. Over/underfitting diagnosis (links to 02.1.1.1).
3. Loss-curve debugging.
4. Reproducibility / seeds.
5. Common training bugs.
