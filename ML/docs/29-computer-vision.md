# 29. Computer Vision

> Hierarchy: `29` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 29.1 Core Tasks - 29.1.1 Recognition · 29.1.2 Architectures
- 29.2 Generation & Practice - 29.2.1 Generation & Deployment

---

# 29.1 Core Tasks

## 29.1.1 Recognition

### 29.1.1.1 Image classification
1. Classification pipeline.
2. Transfer learning / pretrained backbones (links to 13.1.1.1).
3. Fine-tuning vs feature extraction.
4. Augmentation (links to 03.2.1.2).
5. Metrics (top-1/top-5) (links to 08).

### 29.1.1.2 Object detection
1. Detection task (bbox + class).
2. Two-stage (Faster R-CNN) vs one-stage (YOLO/SSD).
3. Anchors & NMS.
4. mAP / IoU.
5. Real-time tradeoffs.

### 29.1.1.3 Segmentation
1. Semantic vs instance vs panoptic.
2. U-Net / Mask R-CNN.
3. SAM (promptable segmentation).
4. IoU / Dice metrics.

## 29.1.2 Architectures

### 29.1.2.1 CNN architectures
1. Classic CNNs (links to 12.1.1.2).
2. ResNet / Inception / EfficientNet.
3. Depth/width/resolution scaling.
4. Mobile architectures (MobileNet).

### 29.1.2.2 Vision Transformers
1. ViT - patches as tokens (links to 16).
2. ViT vs CNN (data needs, inductive bias).
3. Hierarchical (Swin).
4. Self-supervised ViT (DINO/MAE) (links to 13.1.1.2).

# 29.2 Generation & Practice

## 29.2.1 Generation & Deployment

### 29.2.1.1 Image generation
1. GANs (links to 14.2.1.1).
2. Diffusion (links to 14.2.1.2).
3. Text-to-image.
4. Super-resolution / inpainting.

### 29.2.1.2 Data, augmentation & deployment
1. Image-augmentation techniques.
2. Labeling for vision.
3. Edge/mobile deployment (links to 36).
4. Inference optimization / quantization (links to 23).
