# 30. Speech & Audio

> Hierarchy: `30` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 30.1 Speech Recognition & Synthesis - 30.1.1 Core Tasks
- 30.2 Audio Foundations & Practice - 30.2.1 Foundations

---

# 30.1 Speech Recognition & Synthesis

## 30.1.1 Core Tasks

### 30.1.1.1 ASR / Speech-to-text (STT)
1. ASR pipeline.
2. Acoustic features (spectrograms/MFCC) (links to 30.2.1.1).
3. Models (CTC, RNN-T, Whisper).
4. Streaming vs offline.
5. WER metric; noise & accents.
6. Speaker diarization.

### 30.1.1.2 Text-to-speech (TTS)
1. TTS pipeline.
2. Neural TTS (Tacotron, VITS).
3. Vocoders (WaveNet / HiFi-GAN).
4. Voice cloning.
5. Prosody / naturalness (MOS).

### 30.1.1.3 Speech-to-speech
1. Cascaded (ASR→MT→TTS) vs direct S2S.
2. Speech translation.
3. Real-time / low-latency S2S.
4. Voice & prosody preservation.
5. End-to-end audio LLMs (links to 28.1.1.3).

# 30.2 Audio Foundations & Practice

## 30.2.1 Foundations

### 30.2.1.1 Audio representations & features
1. Waveform vs spectrogram.
2. Mel-spectrogram, MFCC.
3. Audio embeddings (links to 13.2.1.2).
4. Self-supervised audio (wav2vec) (links to 13.1.1.2).

### 30.2.1.2 Streaming, real-time & deployment
1. Streaming inference & latency.
2. Chunking/buffering audio.
3. Voice activity detection (VAD).
4. Edge deployment (links to 36).
