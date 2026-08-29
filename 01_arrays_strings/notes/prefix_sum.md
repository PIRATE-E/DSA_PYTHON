# 🧮 Prefix Sum Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Prefix Sum interview prompt, identify the exact variation and sub-type, state whether Lookup Key equals Storage Key, select the base case (`{0: 1}` vs `{0: -1}`), and execute the clean $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Prefix Sum converts an $\mathcal{O}(N^2)$ brute-force accumulation over contiguous subarrays into an $\mathcal{O}(1)$ complementary lookup by materializing cumulative history.

- **The Tape Measure Metaphor (Cumulative Distance):**
  Imagine rolling out a tape measure along a road. To find the exact distance between mile marker $i$ and mile marker $j$, you never walk the distance again. You simply read the measurement at $j$ and subtract the measurement at $i - 1$:
  $$\text{SubarraySum}(i, j) = \text{Prefix}[j] - \text{Prefix}[i - 1]$$
- **The Running Financial Ledger (Complement Hashing):**
  Imagine an accountant tracking net balance. To know if any past transaction block produced a profit of exactly $K$, the accountant asks: *"Did my cumulative ledger ever stand at exactly $(\text{CurrentBalance} - K)$ in the past?"* If yes, the slice between that historical checkpoint and now sums to $K$.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Action | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Prefix Accumulate** | `curr_sum += x` | Integrates incoming element into cumulative total | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `current_sum += num` |
| **Complement Lookup** | `map.get(curr_sum - k)` | Queries historical frequency or earliest index | $\mathcal{O}(1)$ average | `needed in prefix_map` |
| **Base-Case Seeding** | `map = {0: 1}` or `{0: -1}` | Handles subarrays starting at index 0 | $\mathcal{O}(1)$ setup | `{0: 1}` or `{0: -1}` |
| **2D Region Query** | $4\text{ lookups} + \text{arithmetic}$ | Computes rectangular subgrid sum in $\mathcal{O}(1)$ | $\mathcal{O}(1)$ query / $\mathcal{O}(R \times C)$ prep | `P[r2][c2] - ...` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Prefix Sum Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Variation 4]
   │                                                 2D Matrix Grid Sum
   │                                                      (LC #304)
   │                                                          ▲
   │                                  [Variation 3]           │
   │                              Modulo Remainder Congruence │
   │                                (LC #974, LC #523, LC #1590)
   │                                          ▲               │
   │                  [Variation 2]           │               │
   │               Binary Parity & Balance    │               │
   │                 (LC #525, LC #1124)      │               │
   │                          ▲               │               │
   │       [Variation 1]      │               │               │
   │       Target Sum K       │               │               │
   │     (LC #560, LC #325)   │               │               │
   │             ▲            │               │               │
   └─────────────┴────────────┴───────────────┴───────────────┴─────────────────────────►
              Phase 1      Phase 2         Phase 3         Phase 4
            (Target K)    (Balance)       (Modulo)        (2D Grid)
              Gentle       Moderate        Steep          Specialty
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Target Sum K (LC #560, LC #325):** The fundamental ledger equation $\text{prefix} - K$. Establishes the Type A (Count / `{0: 1}`) vs Type B (Length / `{0: -1}`) split.
2. **Phase 2: Binary Parity & Balance (LC #525, LC #1124):** Problem space transformation. Teaches mapping arbitrary pairs (0/1, even/odd) to $+1/-1$ so Target becomes $K = 0$.
3. **Phase 3: Modulo Remainder Congruence (LC #974, LC #523, LC #1590):** Number theory integration. Subarray divisible by $K \iff \text{Prefix}[j] \equiv \text{Prefix}[i-1] \pmod K$.
4. **Phase 4: 2D Matrix Inclusion-Exclusion (LC #304):** Geometric extension. Precomputes $(R+1) \times (C+1)$ coordinate boundaries for $\mathcal{O}(1)$ rectangle sum queries.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Prefix Sum Decision Tree
========================================================================================
[ Contiguous Subarray Problem Involving Sums / Divisibility / Negatives / Parity ]
│
├── 1. Is the problem on a 2D GRID / MATRIX?
│   └── ➔ Variation 4: 2D Matrix Prefix Sum (LC #304)
│       └── Precompute (R+1) x (C+1) grid; query in O(1) via Inclusion-Exclusion
│
└── 2. Is the problem on a 1D LINEAR ARRAY?
    │
    ├── A. Involves DIVISIBILITY or MULTIPLE of K (sum % K == 0)?
    │   └── ➔ Variation 3: Modulo Remainder Arithmetic
    │       ├── Need COUNT of divisible subarrays? ➔ Type A: Base {0: 1} (LC #974)
    │       ├── Need VALID LENGTH >= 2? ➔ Type B: Base {0: -1}, never overwrite (LC #523)
    │       └── Need SHORTEST removal? ➔ Type C: Base {0: -1}, always overwrite (LC #1590)
    │
    ├── B. Involves 2-TEAM EQUILIBRIUM ("Equal 0s and 1s", "Equal evens/odds")?
    │   └── ➔ Variation 2: Binary Parity / Balance (LC #525, LC #1124)
    │       ├── Transform: Team A -> +1, Team B -> -1 (Target K = 0)
    │       └── Base Case: {0: -1}, never overwrite (.setdefault) to maximize span
    │
    └── C. Involves DIRECT INTEGER TARGET K (positives, negatives, zeros)?
        └── ➔ Variation 1: Target Sum K
            ├── "HOW MANY subarrays sum to K?" ➔ Type A: Map {sum: freq}, Base {0: 1} (LC #560)
            └── "LONGEST subarray summing to K?" ➔ Type B: Map {sum: idx}, Base {0: -1} (LC #325)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix & Interview Trigger Phrase Dictionary

| Variation | Core Trigger Keywords | Hidden Mathematical Clue | Base Case | Anchor Problem |
| :--- | :--- | :--- | :--- | :--- |
| **V1A: Target Sum (Count)** | "Number of subarrays summing to k", "total occurrences" | Map: `{sum: freq}`; `count += map[sum - k]` | `{0: 1}` | LC #560 |
| **V1B: Target Sum (Length)** | "Longest subarray with sum k", "maximum length" | Map: `{sum: earliest_idx}`; `max_len = max(...)` | `{0: -1}` | LC #325 |
| **V2: Binary Equilibrium** | "Equal 0s and 1s", "equal evens and odds" | Transform to $+1/-1$; Target $K = 0$; Map: `{sum: earliest_idx}` | `{0: -1}` | LC #525 |
| **V2: Majority Domination** | "Longest well-performing interval", "more good than bad" | Transform $+1/-1$; check `sum > 0` or lookup `sum - 1` | `{0: -1}` | LC #1124 |
| **V3A: Modulo (Count)** | "Subarrays divisible by k", "sum is multiple of k" | Remainder congruence: `P[j] % K == P[i-1] % K` | `{0: 1}` | LC #974 |
| **V3B: Modulo (Length Check)** | "Continuous subarray sum multiple of k, length >= 2" | Remainder index tracking; check $i - \text{earliest} \ge 2$ | `{0: -1}` | LC #523 |
| **V3C: Modulo (Shortest)** | "Remove shortest subarray so sum divisible by p" | Excess remainder $T$; Lookup `(rem - T) % p`; always overwrite | `{0: -1}` | LC #1590 |
| **V4: 2D Matrix Region** | "Sum of submatrix in O(1)", "range sum query 2D" | Geometric 2D Inclusion-Exclusion on padded table | Precomputed | LC #304 |
| **⏳ Deferred Domain** | "Substrings with even counts of each vowel" | Bitmask parity tracking | ⏳ Deferred | Bit Manipulation |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. The Fundamental 1D Prefix Sum Equation
- **The Way:** The sum of any contiguous slice `nums[i..j]` equals the prefix sum up to $j$ minus the prefix sum up to $i - 1$.
- **Equation:**
  $$\sum_{m=i}^{j} \text{nums}[m] = \text{Prefix}[j] - \text{Prefix}[i - 1] = K \iff \text{Prefix}[i - 1] = \text{Prefix}[j] - K$$

### 2. The Universal Target & Key Matrix
- **The Way:** When Target $K = 0$, the complement lookup key is identical to the storage key. When Target $K \ne 0$, the lookup key splits into `current_sum - K`.
- **Target Matrix:**
```text
Title: Universal Target Matrix — Key Bifurcation Rule
========================================================================================
Problem Type          Target Desired in Slice     Lookup Formula            Storage Key      Key Relationship
─────────────────────────────────────────────────────────────────────────────────────────────────────────────
LC #560 (Sum = K)     Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #325 (Longest K)   Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #525 (Equal 0/1)   Target = 0 (Zero Balance)   current_sum - 0           current_sum      SAME KEY  (Identical)
LC #974 (Count Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #523 (Valid Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #1590 (Remove T)   Target Rem = T (Excess)     (current_rem - T) % p     current_rem      TWO KEYS (Different)
========================================================================================
```

### 3. Modulo Remainder Congruence
- **The Way:** A subarray sum is divisible by $K$ if and only if the prefix sum at the end has the exact same remainder modulo $K$ as the prefix sum before the start.
- **Equation:**
  $$(\text{Prefix}[j] - \text{Prefix}[i - 1]) \pmod K = 0 \iff \text{Prefix}[j] \pmod K = \text{Prefix}[i - 1] \pmod K$$

### 4. 2D Matrix Inclusion-Exclusion Formula
- **The Way:** To query the sum of rectangle $[r1, c1]$ to $[r2, c2]$ on a 1-indexed padded grid, take the bottom-right rectangle, subtract top and left overhangs, and add back the doubly-subtracted top-left corner.
- **Equation:**
  $$\text{RegionSum} = P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]$$

---

## 🐍 7. Code Templates

### Template 1: Type A — Count of Subarrays with Sum K (LC #560)
```python
def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    """Counts contiguous subarrays summing to k using frequency hash map."""
    prefix_map = {0: 1}
    current_sum = 0
    total_count = 0
    for num in nums:
        current_sum += num
        needed = current_sum - k
        if needed in prefix_map:
            total_count += prefix_map[needed]
        prefix_map[current_sum] = prefix_map.get(current_sum, 0) + 1
    return total_count
```

### Template 2: Type B — Longest Subarray with Sum K (LC #325)
```python
def max_subarray_len_k(nums: list[int], k: int) -> int:
    """Finds maximum length of contiguous subarray summing to k."""
    prefix_map = {0: -1}
    current_sum = 0
    max_len = 0
    for inx, num in enumerate(nums):
        current_sum += num
        needed = current_sum - k
        if needed in prefix_map:
            max_len = max(max_len, inx - prefix_map[needed])
        prefix_map.setdefault(current_sum, inx)
    return max_len
```

### Template 3: Variation 2 — Binary Parity / Equilibrium (LC #525)
```python
def find_max_length_parity(nums: list[int]) -> int:
    """Finds maximum length of contiguous subarray with equal 0s and 1s."""
    prefix_map = {0: -1}
    balance = 0
    max_len = 0
    for inx, num in enumerate(nums):
        balance += 1 if num == 1 else -1
        if balance in prefix_map:
            max_len = max(max_len, inx - prefix_map[balance])
        else:
            prefix_map[balance] = inx
    return max_len
```

### Template 4: Variation 3 — Modulo Remainder Congruence (LC #974)
```python
def subarrays_div_by_k(nums: list[int], k: int) -> int:
    """Counts contiguous subarrays whose sum is divisible by k."""
    prefix_map = {0: 1}
    current_sum = 0
    count = 0
    for num in nums:
        current_sum += num
        rem = current_sum % k
        if rem in prefix_map:
            count += prefix_map[rem]
        prefix_map[rem] = prefix_map.get(rem, 0) + 1
    return count
```

### Template 5: Variation 4 — 2D Matrix Region Query (LC #304)
```python
class NumMatrix:
    """Precomputes 2D prefix sums for O(1) rectangle region sum queries."""
    def __init__(self, matrix: list[list[int]]):
        if not matrix or not matrix[0]:
            return
        R, C = len(matrix), len(matrix[0])
        self.P = [[0] * (C + 1) for _ in range(R + 1)]
        for r in range(R):
            for c in range(C):
                self.P[r + 1][c + 1] = (matrix[r][c] + self.P[r][c + 1]
                                       + self.P[r + 1][c] - self.P[r][c])

    def sumRegion(self, r1: int, c1: int, r2: int, c2: int) -> int:
        return (self.P[r2 + 1][c2 + 1] - self.P[r1][c2 + 1]
                - self.P[r2 + 1][c1] + self.P[r1][c1])
```

---

## 🔬 8. Python Memory Reality

```text
Title: Hash Map Lookups & On-The-Fly Streaming in RAM
========================================================================================
1. CPython Dict Architecture:
   Python dictionaries use open addressing with perturbation probing. Key lookups
   (needed in prefix_map) take O(1) average time. Integer keys hash directly to their values,
   minimizing hash computation overhead.

2. On-The-Fly Streaming vs Pre-Built Hash Map:
   NEVER pre-build a prefix map across the entire array before running lookups.
   Pre-building allows future indices (j > current_i) to satisfy the complement query,
   falsely counting future subarrays and creating a catastrophic time-travel bug!
   Streaming on-the-fly ensures the map only contains valid historical checkpoints (j <= i).

3. Setdefault Overwrite Prevention:
   prefix_map.setdefault(current_sum, inx) writes to the dictionary ONLY if current_sum
   is not already present. This preserves the earliest historical index in O(1) time,
   maximizing the subarray span (inx - earliest_idx) for Type B problems.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. The Walrus Operator Boolean Precedence Trap
- **Mistake:** Writing `if (_ := map.get(target, 0) != 0):`.
- **Why It Fails:** Python inequality `!=` binds tighter than walrus `:=`. This assigns boolean `True` or `False` to `_` rather than the retrieved integer count, destroying frequency accumulation.
- **10-Second Recall Fix:** Parenthesize or write clean checks: `if (val := map.get(target, 0)):` or `if target in map:`.

### 2. The Time-Travel Lookahead Bug
- **Mistake:** Pre-populating the hash map with all prefix sums of the entire array before starting the search loop.
- **Why It Fails:** Querying `current_sum - k` against a pre-built map matches future prefix sums that occur *after* the current index, counting invalid non-causal slices.
- **10-Second Recall Fix:** Stream on-the-fly. Populate `prefix_map[current_sum]` only *after* querying for `current_sum - k`.

### 3. The Index 0 Truthiness Trap
- **Mistake:** Writing `if old_idx:` when checking if a prefix sum has been seen before.
- **Why It Fails:** In Python, integer `0` evaluates to `False`. If the complement was recorded at index `0`, `if old_idx:` falsely evaluates to `False` and skips the valid match!
- **10-Second Recall Fix:** Check key existence explicitly: `if needed in prefix_map:` or `if (old_idx := map.get(needed)) is not None:`.

### 4. Overwriting in Longest vs Shortest Subarray
- **Mistake:** Overwriting existing index in Longest Subarray, or preserving earliest index in Shortest Subarray.
- **Why It Fails:** For **Longest** Subarray (LC #325, #525), you need the earliest index to maximize $(i - \text{idx})$. For **Shortest** Subarray (LC #1590), you need the latest index to minimize $(i - \text{idx})$.
- **10-Second Recall Fix:** Longest $\to$ never overwrite (`.setdefault()`). Shortest $\to$ always overwrite (`map[key] = i`).

### 5. 2D Coordinate Shift on Padded Matrices
- **Mistake:** Using unpadded coordinates on a 1-indexed $(R+1) \times (C+1)$ prefix matrix.
- **Why It Fails:** The prefix table has an extra row and column of zeros to eliminate boundary checks. Querying $P[r2][c2]$ queries the wrong cell.
- **10-Second Recall Fix:** The unpadded formula shifts by $+1$: $P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]$.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Subarray Sum Equals K** | LC #560 | [`01_lc560_subarray_sum_equals_k.py`](../code/array_prefix_sum/01_lc560_subarray_sum_equals_k.py) | Type A: Count | Map: `{sum: freq}`, base `{0: 1}`; `count += map[sum - k]`; handles negatives and zeros in single pass. |
| **02** | **Longest Subarray Sum K** | LC #325 | [`02_lc325_longest_subarray_sum_k.py`](../code/array_prefix_sum/02_lc325_longest_subarray_sum_k.py) | Type B: Length | Map: `{sum: earliest_idx}`, base `{0: -1}`; `.setdefault()` preserves earliest index; maximize span. |
| **03** | **Contiguous Array (0s & 1s)** | LC #525 | [`03_lc525_contiguous_array.py`](../code/array_prefix_sum/03_lc525_contiguous_array.py) | Variation 2: Balance | Balance generator: $0 \to -1, 1 \to +1$; Target $K = 0$; map `{balance: earliest_idx}`, base `{0: -1}`. |
| **04** | **Well-Performing Interval** | LC #1124 | [`04_lc1124_longest_well_performing_interval.py`](../code/array_prefix_sum/04_lc1124_longest_well_performing_interval.py) | Variation 2: Domination | Score $>8 \to +1, \le 8 \to -1$; if `sum > 0` len is `i+1`, else lookup `sum - 1`; `.setdefault()` preserves earliest. |
| **05** | **Subarrays Divisible by K** | LC #974 | [`05_lc974_subarray_sums_divisible_by_k.py`](../code/array_prefix_sum/05_lc974_subarray_sums_divisible_by_k.py) | Variation 3: Modulo | Remainder congruence: $P[j] \% K == P[i-1] \% K$; Map: `{rem: freq}`, base `{0: 1}`; `count += map[rem]`. |
| **06** | **Continuous Subarray Sum** | LC #523 | [`06_lc523_continuous_subarray_sum.py`](../code/array_prefix_sum/06_lc523_continuous_subarray_sum.py) | Variation 3: Modulo | Remainder index tracking: Map: `{rem: earliest_idx}`, base `{0: -1}`; validate $i - \text{earliest} \ge 2$. |
| **07** | **Make Sum Divisible by P** | LC #1590 | [`07_lc1590_make_sum_divisible_by_p.py`](../code/array_prefix_sum/07_lc1590_make_sum_divisible_by_p.py) | Variation 3: Modulo | Excess remainder $T$; Lookup `(rem - T) % p`; Map: `{rem: latest_idx}` (always overwrite); guard `min_len < N`. |
| **08** | **Range Sum Query 2D** | LC #304 | [`08_lc304_range_sum_query_2d.py`](../code/array_prefix_sum/08_lc304_range_sum_query_2d.py) | Variation 4: 2D Matrix | 2D Inclusion-Exclusion on $(R+1) \times (C+1)$ grid; Precompute in `__init__`, query in $\mathcal{O}(1)$. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Variation 1: Target Sum K Guide](prefix_sum/01_target_sum_k.md):** Detailed derivation of LC #560 and LC #325 with full line-by-line traces.
- 📗 **[Variation 2: Equilibrium & Domination Guide](prefix_sum/02_equilibrium_domination.md):** 2-team scoring transformations, zero balance, and majority domination.
- 📙 **[Variation 3: Modulo Remainder Arithmetic Guide](prefix_sum/03_modulo_arithmetic.md):** Remainder congruence theorems, negative modulo handling in Python, and shortest removal.
- 📕 **[Variation 4: 2D Matrix Inclusion-Exclusion Guide](prefix_sum/04_matrix_2d.md):** 2D geometric proofs, padded boundary arrays, and coordinate shift derivations.
