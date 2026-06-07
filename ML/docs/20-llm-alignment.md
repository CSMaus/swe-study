# 20. LLM Alignment

> Hierarchy: `20` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 20.1 Reward-Based Alignment - 20.1.1 RLHF · 20.1.2 Reward-Free / Direct
- 20.2 Alignment Quality & Issues - 20.2.1 Objectives & Failure Modes

---

# 20.1 Reward-Based Alignment

## 20.1.1 RLHF

### 20.1.1.1 Reward modeling
1. Reward model - predicting human preference.
2. Bradley-Terry pairwise preference loss.
3. Training the RM from preference pairs.
4. RM overfitting & calibration.
5. RM ensembles & uncertainty.

### 20.1.1.2 PPO & RL fine-tuning
1. PPO loop - policy optimized against the reward.
2. KL penalty to the reference model.
3. Value function / advantage estimation.
4. RLHF instability.
5. GRPO and simpler RL variants.

### 20.1.1.3 Preference data collection
1. Human pairwise comparisons.
2. Annotation guidelines & quality.
3. Ranking vs rating schemes.
4. Cost & scale.
5. Annotator bias.

## 20.1.2 Reward-Free / Direct

### 20.1.2.1 DPO & variants
1. DPO - direct preference optimization, no separate RM.
2. DPO loss intuition.
3. IPO / KTO / ORPO variants.
4. DPO vs PPO - simplicity vs performance.
5. Reference model & the beta parameter.

### 20.1.2.2 RLAIF & constitutional AI
1. RLAIF - AI feedback replacing human labels.
2. Constitutional AI - principles + self-critique.
3. Scalability of AI feedback.
4. Bias of AI judges (links to 26).

# 20.2 Alignment Quality & Issues

## 20.2.1 Objectives & Failure Modes

### 20.2.1.1 Reward hacking & over-optimization
1. Reward hacking - exploiting RM flaws.
2. Over-optimization - KL drift degrading quality.
3. Goodhart's law.
4. Length bias / sycophancy induced by RLHF.
5. Mitigations - KL control, RM ensembles.

### 20.2.1.2 Helpfulness/harmlessness tradeoff
1. Helpful vs harmless tension.
2. Over-refusal.
3. Balancing in preference data.
4. Multi-objective alignment.

### 20.2.1.3 Alignment tax & evaluation
1. Alignment tax - capability loss from alignment.
2. Evaluating alignment - win rates, AlpacaEval, Chatbot Arena (links to 26).
3. Sycophancy & bias evaluation.
4. Safety benchmarks (links to 27).
