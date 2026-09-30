# 🧩 Two Sum & The Complement Lookup Pattern

> **Core Identity:** Reducing $\mathcal{O}(N^2)$ brute-force pair comparisons to a single $\mathcal{O}(N)$ streaming pass by asking whether $\text{Target} - x$ is present in a hash map of previously seen values.  
> **Master Anchor Problem:** LeetCode #1 (Two Sum).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Two Sum (LeetCode 1)](https://youtu.be/KLlXCFG5TnA)** — Visual walkthrough of brute-force vs hash map single-pass execution.
- 🎥 **[take U forward — Two Sum Check & Return Indices](https://youtu.be/UXDSeD9mN-k)** — Complete complexity analysis and hash map mechanics.

---

## 🌍 1. Physical Metaphor: The Missing Puzzle Piece

Imagine assembling a jigsaw puzzle with a target edge width:
- A new piece with width $x = 7$ arrives.
- The target width is $10$.
- You calculate the exact missing dimension: $\text{complement} = 10 - 7 = 3$.
- Instead of rummaging through an unsorted pile on the floor ($\mathcal{O}(N)$), you glance at a magnetic wall board (**Hash Map**) holding previously labeled pieces.
- If a piece of width $3$ is hanging on the board, you immediately pull both and declare a match!
- If not, you pin piece $7$ to the board for future arrivals.

---

## ⚡ 2. The Universal Target Matrix Protocol

Per workspace constitutional standards, complement lookups bifurcate based on the target:

| Condition | Mathematical Formulation | Lookup Key vs Storage Key | Core Implication |
| :--- | :--- | :--- | :--- |
| **$\text{Target} = 0$** | $X + Y = 0 \implies Y = -X$ | $\text{Lookup Key} = -\text{Storage Key}$ | Looking for negation of current element |
| **$\text{Target} \ne 0$**| $X + Y = K \implies Y = K - X$ | $\text{Lookup Key} = K - \text{Storage Key}$ | Looking for arithmetic difference |

---

## 👁️ 3. Visual Model: Single-Pass Ingestion Trace

```text
Title: Single-Pass Two Sum Execution Trace (Target = 9)
========================================================================================
Array: [ 2 , 7 , 11 , 15 ]

Step 1: i = 0, num = 2
  - complement = 9 - 2 = 7
  - 7 in seen? NO!
  - seen[2] = 0. seen: { 2: 0 }

Step 2: i = 1, num = 7
  - complement = 9 - 7 = 2
  - 2 in seen? YES! Index is seen[2] = 0.
  - Return [0, 1]! Match found in O(1) step!
========================================================================================
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Two Sum Practice

1. The Self-Pairing Glitch (Two-Pass Trap):
   - Mistake: Pre-filling the entire hash map with all numbers before checking complements.
   - Why it fails: If target = 6 and nums = [3, 2, 4], checking 6 - 3 finds the same 3 at index 0, returning [0, 0] when only a single 3 exists!
   - Correct: Check complement BEFORE adding the current element to the map.

2. Index Overwrite on Duplicate Numbers:
   - Mistake: Worrying that duplicate numbers will overwrite map entries.
   - Why it's a non-issue: In a single pass, when the second duplicate arrives, it immediately queries the map and finds the first duplicate waiting, resolving instantly.
```
