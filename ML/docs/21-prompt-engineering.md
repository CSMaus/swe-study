# 21. Prompt Engineering

> Hierarchy: `21` → Subtopic → Chapter → Subchapter (leaf). Themes unite foundational + deep. Not split by difficulty.

## Tree
- 21.1 Prompting Techniques - 21.1.1 Core Prompting · 21.1.2 Advanced Prompting
- 21.2 Reliability & Operations - 21.2.1 Robustness · 21.2.2 Prompt Management

---

# 21.1 Prompting Techniques

## 21.1.1 Core Prompting

### 21.1.1.1 Zero/few-shot & in-context learning
1. Zero-shot vs few-shot.
2. In-context learning - learning from in-prompt examples.
3. Example selection & ordering.
4. ICL-mechanism debate.
5. Demonstration-format sensitivity.
6. Number of shots vs context cost.

### 21.1.1.2 Chain-of-thought & reasoning
1. CoT - eliciting step-by-step reasoning.
2. Zero-shot CoT ("let's think step by step").
3. Few-shot CoT exemplars.
4. When CoT helps (reasoning tasks).
5. CoT faithfulness - rationalization risk.
6. Reasoning models (o1-style) vs prompted CoT.

### 21.1.1.3 System prompts & roles
1. System/user/assistant roles.
2. Persona/role setting.
3. Instruction hierarchy (links to 27).
4. System prompt for behavior control.
5. Chat-template alignment with training (links to 19.2.1.1).

## 21.1.2 Advanced Prompting

### 21.1.2.1 Self-consistency, ToT, decomposition
1. Self-consistency - sample many, majority-vote.
2. Tree-of-Thoughts - search over reasoning paths.
3. Least-to-most / decomposition (links to 24.4.2.2).
4. ReAct - reasoning + acting (links to 25).
5. Cost of these methods.

### 21.1.2.2 Structured output & function calling
1. JSON/schema-constrained output.
2. Function/tool-calling format (links to 25).
3. Constrained decoding for structure (links to 22).
4. Pydantic/grammar-guided output (links to 39).
5. Parsing, validation & retries.

# 21.2 Reliability & Operations

## 21.2.1 Robustness

### 21.2.1.1 Prompt sensitivity & robustness
1. Sensitivity to phrasing/format.
2. Order/position effects (links to 24.6.1.3).
3. Robustness testing across paraphrases.
4. Brittleness across model versions.
5. Delimiters & formatting for stability.

### 21.2.1.2 Prompt injection (basics)
1. Direct prompt injection.
2. Indirect injection via content (links to 24.9.3.2, 27).
3. Jailbreaks (links to 27).
4. Defenses - delimiting, instruction hierarchy.
5. Why prompting alone can't fully prevent it.

## 21.2.2 Prompt Management

### 21.2.2.1 Templating, versioning & optimization
1. Prompt templates & variables.
2. Versioning & A/B testing prompts.
3. Automatic optimization (DSPy, APE).
4. Prompt-management tooling.
5. Eval-driven iteration (links to 26).
