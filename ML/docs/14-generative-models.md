# 14. Generative Models

> Hierarchy: `14` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 14.1 Likelihood & Latent Models - 14.1.1 Models
- 14.2 Implicit & Iterative Models - 14.2.1 Models

---

# 14.1 Likelihood & Latent Models

## 14.1.1 Models

### 14.1.1.1 Autoencoders & VAEs
1. Autoencoder (encode-decode).
2. Latent space.
3. VAE - probabilistic, KL + reconstruction.
4. Reparameterization trick.
5. Uses (denoising, anomaly (links to 06.2.2.1), representation).

### 14.1.1.2 Autoregressive generative models
1. Autoregressive factorization (links to 18.1.1.1).
2. PixelRNN/CNN, audio (WaveNet).
3. LLMs as autoregressive (links to 16).
4. Sampling (links to 22).

# 14.2 Implicit & Iterative Models

## 14.2.1 Models

### 14.2.1.1 GANs
1. Generator vs discriminator.
2. Adversarial / minimax training.
3. Mode collapse & instability.
4. Variants (DCGAN, StyleGAN).
5. Evaluation (FID).

### 14.2.1.2 Diffusion models
1. Forward/reverse diffusion.
2. Denoising objective.
3. Sampling (DDPM/DDIM) & step count.
4. Conditioning (text→image, classifier-free guidance).
5. Latent diffusion (Stable Diffusion).
6. Cost/latency.

### 14.2.1.3 Normalizing flows
1. Invertible transformations.
2. Exact likelihood.
3. vs GAN/VAE.
4. Use cases.
