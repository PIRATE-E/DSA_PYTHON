# 🧮 Complement Lookup Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Two Sum or complement matching prompt, identify the target equation, state the Universal Target Matrix lookup key, and execute the single-pass $\mathcal{O}(N)$ hash map implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Complement lookup transforms nested brute-force comparisons $\mathcal{O}(N^2)$ into a single streaming pass $\mathcal{O}(N)$ by asking: *"Have I already seen the missing piece that completes the target equation?"*

- **The Missing Puzzle Piece Metaphor:**
  Imagine assembling a jigsaw puzzle with a target edge width. As each piece $x$ arrives on a conveyor belt, you calculate the exact missing dimension needed to complete the edge: $\text{complement} = \text{Target} - x$. Instead of searching through the unsorted pile on the floor, you glance at a magnetic board of previously cataloged pieces (**Hash Map**). If the complement is hanging on the board, you immediately pull both pieces and declare a match! If not, you pin piece $x$ to the board and await future arrivals.
- **Single-Pass Ingestion Invariant:**
  Never pre-populate the hash map with all elements if an element cannot be paired with itself! Checking the map *before* inserting the current element guarantees that an item never matches against itself (e.g., $3 + 3 = 6$ when only one $3$ exists in `nums`).

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Compute Delta** | `diff(target, x)` | Calculates required partner | $\mathcal{O}(1)$ strict | `complement = target - num` |
| **Probe Seen** | `contains(seen, c)` | Checks if complement exists | $\mathcal{O}(1)$ avg | `if complement in seen:` |
| **Catalog Element**| `record(seen, x, i)`| Stores element and index | $\mathcal{O}(1)$ avg | `seen[num] = i` |
| **Tuple Sum Split**| `split_n_sum(a, b)` | Combines halves in 4Sum II | $\mathcal{O}(N^2)$ time & space | `count_map[x + y] += 1` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Complement Lookup Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                              [Archetype 2: Tuple Splitting]
   │                                            4Sum II & Midpoint Meet-in-the-Middle
   │                                                           (LC #454 ⏳)
   │                                                              ▲
   │       [Archetype 1: Single-Pass Two Sum]                     │
   │       Linear Complement & Index Pairing                      │
   │                     (LC #1 ⏳)                                │
   │                          ▲                                   │
   └──────────────────────────┴───────────────────────────────────┴─────────────────────►
                            Phase 1                             Phase 2
                         Gentle Slope                           Moderate
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Single-Pass Two Sum (LC #1 ⏳):** Foundational complement pattern. Enforces checking the dictionary before insertion to avoid self-pairing, mapping `value -> index`.
2. **Phase 2: Tuple Splitting / Meet-in-the-Middle (LC #454 ⏳):** Reduces 4-array search $\mathcal{O}(N^4)$ down to $\mathcal{O}(N^2)$ by pairing arrays $(A, B)$ into sum frequencies and querying complements against $(C, D)$.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Complement Lookup 30-Second Archetype Decision Tree
========================================================================================
[ Problem Asks for Pairs or Tuples Summing to a Given Target ]
│
├── 1. Involves TWO ELEMENTS in a single array summing to Target?
│   └── ➔ [ARCHETYPE 1: SINGLE-PASS TWO SUM]
│       └── Anchor: LC #1 (Two Sum ⏳)
│       └── Invariant: Check if (target - num) in seen before seen[num] = i
│
└── 2. Involves FOUR ARRAYS where A[i] + B[j] + C[k] + D[l] == 0?
    └── ➔ [ARCHETYPE 2: TUPLE SPLITTING / MEET-IN-THE-MIDDLE]
        └── Anchor: LC #454 (4Sum II ⏳)
        └── Invariant: Hash map stores sums of A+B; iterate C+D looking for -(c + d)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Dictionary Storage Key | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Single-Pass Two Sum** | "Two sum", "pair sum equals target", "indices of two numbers" | Compute `target - num`; check `seen`; return `[seen[comp], i]` | Value $\to$ Index (`seen[num] = i`) | LC #1 ⏳ |
| **2: Tuple Splitting** | "4Sum II", "four lists sum to zero", "count tuples" | Split into $2 + 2$: hash sums of $A + B$; query $-(C + D)$ | Pair Sum $\to$ Frequency Count | LC #454 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The Universal Target Matrix Protocol
Per workspace constitutional law, complement hashing bifurcates based on whether target equals zero:

| Condition | Mathematical Formulation | Lookup Key vs Storage Key | Core Implication |
| :--- | :--- | :--- | :--- |
| **$\text{Target} = 0$** | $X + Y = 0 \implies Y = -X$ | $\text{Lookup Key} = -\text{Storage Key}$ | Looking for negation of current element |
| **$\text{Target} \ne 0$**| $X + Y = K \implies Y = K - X$ | $\text{Lookup Key} = K - \text{Storage Key}$ | Looking for arithmetic difference |

### 2. Single-Pass Execution Sequence (LC #1)
1. **The Invariant Sentence:** Querying the complement prior to inserting the current item guarantees distinct index pairs without auxiliary index filtering.
2. **The Sequence:**
   $$\text{for } i, x \text{ in enumerate(nums):}$$
   $$\quad \text{comp} = \text{target} - x$$
   $$\quad \text{if comp in seen}: \text{return } [\text{seen}[\text{comp}], i]$$
   $$\quad \text{seen}[x] = i$$

### 3. Meet-in-the-Middle Tuple Combination (LC #454)
1. **The Invariant Sentence:** Splitting four arrays of size $N$ into two pairs reduces an impossible $\mathcal{O}(N^4)$ search into two manageable $\mathcal{O}(N^2)$ quadratic passes.
2. **The Equation:**
   $$(A[i] + B[j]) + (C[k] + D[l]) = 0 \implies -(C[k] + D[l]) = A[i] + B[j]$$

---

## 🐍 7. Code Templates

### Template 1: Single-Pass Two Sum
```python
def two_sum_template(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}  # num -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []
```

### Template 2: 4Sum II (Meet-in-the-Middle)
```python
from collections import defaultdict

def four_sum_count_template(A: list[int], B: list[int], C: list[int], D: list[int]) -> int:
    ab_sums: dict[int, int] = defaultdict(int)  # sum -> frequency

    # Phase 1: Record all sums of A and B in O(N^2)
    for a in A:
        for b in B:
            ab_sums[a + b] += 1

    count = 0
    # Phase 2: Query complement sums -(c + d) in O(N^2)
    for c in C:
        for d in D:
            target = -(c + d)
            if target in ab_sums:
                count += ab_sums[target]

    return count
```

---

## 🔬 8. Python Memory Reality

```text
Title: Memory Access & Key Lookups in Complement Hashing
========================================================================================
1. Dict Overhead vs Tuple Keys:
   - In Two Sum: dict[int, int] stores 8-byte integer values; highly memory efficient.
   - In 4Sum II: defaultdict(int) stores cumulative counts, avoiding KeyError branch overhead.

2. Hash Table Lookup Latency:
   - dict lookup 'if complement in seen:' evaluates hash(complement) & mask in C.
   - Resolves in ~20 to 50 nanoseconds (single memory dereference).
   - In contrast, linear scan across N=10^4 takes ~10,000 pointer hops (cache thrashing).
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Two-Pass Self-Pairing Glitch
- **Mistake:** Pre-filling `seen = {num: i for i, num in enumerate(nums)}` and then checking `target - num in seen`.
- **Why It Fails:** If `target = 6` and `nums = [3, 2, 4]`, checking `6 - 3 = 3` finds the same `3` at index 0, returning `[0, 0]` when no second 3 exists!
- **10-Second Recall Fix:** Always use a single pass: check `complement in seen` *before* adding `num` to `seen`.

### 2. Overwriting Duplicate Values Prematurely
- **Mistake:** In a two-pass approach, storing duplicates overwrites the first index with the second index, losing the original position.
- **Why It Fails:** Single pass avoids this naturally because the moment the second duplicate arrives, it finds the first duplicate already waiting in `seen`.
- **10-Second Recall Fix:** Single pass guarantees immediate match on the second arrival.

### 3. Negation Sign Error in Meet-in-the-Middle
- **Mistake:** In 4Sum II, searching for `c + d` instead of `-(c + d)`.
- **Why It Fails:** $(a + b) + (c + d) = 0 \implies a + b = -(c + d)$. Searching for positive `c + d` matches only when the sum is zero.
- **10-Second Recall Fix:** Always negate: `target = -(c + d)`.

### 4. Forgetting `seen` Clears on Multiple Test Cases
- **Mistake:** Using a global or class-level dictionary across multiple test invocations.
- **Why It Fails:** Stale values from test case 1 pollute lookups for test case 2.
- **10-Second Recall Fix:** Allocate `seen = {}` locally inside the function scope.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Two Sum** | LC #1 ⏳ | `code/complement_lookup/03_lc1_two_sum.py` ⏳ | Archetype 1: Two Sum | Single-pass complement lookup; check before insert to prevent self-pairing. |
| **02** | **4Sum II** | LC #454 ⏳ | `code/complement_lookup/04_lc454_4sum_ii.py` ⏳ | Archetype 2: Tuple Splitting | Split $4 \to 2+2$: hash sums of $A+B$; query complement $-(c+d)$ against map. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Two Sum Complement Patterns](complement_lookup/01_two_sum_complement.md):** The Universal Target Matrix, single-pass invariant, and self-pairing guards.
- 📗 **[Tuple Splitting / Meet-in-the-Middle](complement_lookup/02_tuple_splitting_meet_in_middle.md):** 4Sum II pair-sum hashing, complement negation, and $O(N^2)$ quadratic reduction.
