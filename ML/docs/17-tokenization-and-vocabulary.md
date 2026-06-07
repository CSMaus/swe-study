# 17. Tokenization & Vocabulary

> Hierarchy: `17` Topic → Subtopic → Chapter → Subchapter (leaf). Themes unite
> foundational + deep angles. Not split by difficulty.

## Tree
- 17.1 Tokenization Algorithms - 17.1.1 Subword Methods · 17.1.2 Vocabulary Construction
- 17.2 Practical Concerns - 17.2.1 Multilingual & Domain · 17.2.2 Token Economics & Pitfalls

---

# 17.1 Tokenization Algorithms

## 17.1.1 Subword Methods

### 17.1.1.1 Byte-Pair Encoding (BPE)
1. BPE algorithm - iterative merging of the most frequent pairs.
2. Byte-level BPE - operating on bytes, no OOV (GPT family).
3. Merge-rule training - building the merge table.
4. Greedy encoding - applying merges in order.
5. Reversibility - byte-level guaranteeing round-trip.

### 17.1.1.2 WordPiece
1. WordPiece - likelihood-based merge criterion (BERT).
2. `##` continuation markers.
3. vs BPE - selection-criterion difference.
4. Greedy longest-match encoding.

### 17.1.1.3 Unigram / SentencePiece
1. Unigram LM - probabilistic, pruning down from a large vocab.
2. SentencePiece - language-agnostic, treats whitespace as a symbol.
3. Subword regularization - sampling segmentations for robustness.
4. vs BPE/WordPiece - tradeoffs.

## 17.1.2 Vocabulary Construction

### 17.1.2.1 Vocab size tradeoffs
1. Vocab size vs sequence length - larger vocab = fewer tokens per text.
2. Embedding-table memory - vocab × d_model (links to 16.2.3.1).
3. Rare-token underfitting.
4. Multilingual vocab pressure.
5. Choosing vocab size for a model.

### 17.1.2.2 Special tokens & control tokens
1. BOS/EOS/PAD/UNK semantics.
2. Chat/role tokens & chat templates.
3. Tool/function-calling tokens.
4. Reserved tokens for fine-tuning.
5. Special-token injection risks (links to 27, 24.9.3.2).

# 17.2 Practical Concerns

## 17.2.1 Multilingual & Domain

### 17.2.1.1 Multilingual tokenization & fairness
1. Token inflation for non-Latin scripts - cost/latency unfairness.
2. Vocab coverage across languages.
3. Byte fallback for unseen scripts.
4. Context-budget impact across languages (links to 24.2.1.4).

### 17.2.1.2 Code & domain tokenization
1. Whitespace/indentation handling in code.
2. Domain vocab - math/chemistry symbols.
3. Digit/number tokenization hurting arithmetic.
4. Custom domain tokenizers.

## 17.2.2 Token Economics & Pitfalls

### 17.2.2.1 Token counting & cost
1. Billing/context measured in tokens, not words.
2. Words-to-tokens ratio rules of thumb.
3. Cost estimation (links to 24.9.1.3).
4. Context-window accounting.

### 17.2.2.2 Tokenization artifacts & failures
1. Glitch tokens - under-trained tokens causing anomalies (e.g. SolidGoldMagikarp).
2. Arithmetic failures from digit tokenization.
3. Trailing-whitespace / boundary effects on generation.
4. Inconsistent segmentation issues.
5. Tokenizer-model mismatch bugs.
