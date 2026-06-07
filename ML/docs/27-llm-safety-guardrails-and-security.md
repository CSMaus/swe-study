# 27. LLM Safety, Guardrails & Security

> Hierarchy: `27` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 27.1 Adversarial Threats - 27.1.1 Attacks
- 27.2 Defenses & Governance - 27.2.1 Guardrails · 27.2.2 Governance

---

# 27.1 Adversarial Threats

## 27.1.1 Attacks

### 27.1.1.1 Jailbreaks & adversarial prompts
1. Jailbreak techniques - role-play, DAN, obfuscation, encoding.
2. Many-shot jailbreaking.
3. Automated adversarial prompts (GCG).
4. Multi-turn / crescendo jailbreaks.
5. Why alignment doesn't fully prevent them (links to 20).
6. Red-teaming.

### 27.1.1.2 Prompt injection (direct & indirect)
1. Direct injection (links to 21.2.1.2).
2. Indirect injection via retrieved/tool content (links to 24.9.3.2).
3. Instruction-hierarchy / system-prompt override.
4. Data exfiltration via injection.
5. Defenses - data/instruction separation, spotlighting.
6. Why it remains an open problem.

### 27.1.1.3 Data poisoning & extraction/inversion
1. Training-data poisoning.
2. Backdoors.
3. Training-data extraction (memorization leakage).
4. Membership inference.
5. Embedding inversion (links to 24.9.3.3).
6. Model extraction/stealing.

# 27.2 Defenses & Governance

## 27.2.1 Guardrails

### 27.2.1.1 Input/output filtering (toxicity, PII)
1. Toxicity detection.
2. PII detection/redaction (links to 24.9.3.3).
3. Input classifiers (e.g. Llama Guard).
4. Output scanning.
5. Latency cost of filters.

### 27.2.1.2 Content moderation & refusal
1. Moderation policies/categories.
2. Refusal behavior & over-refusal (links to 20.2.1.2).
3. Moderation APIs.
4. Calibrating strictness.
5. Jailbreak resistance of moderation.

### 27.2.1.3 Hallucination mitigation
1. Grounding/RAG to reduce hallucination (links to 24.6.2.1).
2. Self-verification / self-consistency (links to 21.1.2.1).
3. Confidence & abstention (links to 22.2.1.3, 24.6.2.3).
4. Fact-checking pipelines.
5. Citation enforcement.

## 27.2.2 Governance

### 27.2.2.1 Output validation & sandboxing of actions
1. Schema/output validation (links to 21.1.2.2).
2. Sandboxing tool/code execution (links to 25).
3. Least-privilege for agent actions.
4. Human approval for high-risk actions.
5. Rate-limiting / circuit breakers.

### 27.2.2.2 Privacy, compliance & auditing
1. Data privacy - PII, retention.
2. Compliance - GDPR/HIPAA/EU AI Act.
3. Audit logging.
4. Data residency & provider data use.
5. Consent & user-data handling.
