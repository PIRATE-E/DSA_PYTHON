# 🪟 Sliding Window Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Sliding Window interview prompt, identify the exact archetype, state its invariant and "way", and execute the clean $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Sliding Window converts an $\mathcal{O}(N^2)$ brute-force search over contiguous array or string slices into a single linear $\mathcal{O}(N)$ pass by maintaining an elastic boundary state.

- **The Conveyor Belt (Fixed-Size Window):**
  Imagine a fixed glass viewing frame of width $K$ hovering over an assembly line. As the belt advances by one item, exactly one new element enters from the right edge, and exactly one expired element falls off the left edge. The sum or frequency updates in $\mathcal{O}(1)$ via simple delta mathematics without re-evaluating the entire interior.
- **The Caterpillar / Accordion (Variable-Size Window):**
  Imagine an inchworm moving across a branch. The head pointer `high` stretches forward exploring new elements and expanding the window. As soon as a validity constraint is broken (e.g., duplicate characters, exceeding budget), the tail pointer `low` contracts forward, shrinking the window until validity is restored.

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Action | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Intake New Item** | `high += 1; add(nums[high])` | Expands right boundary and integrates item into state | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `window_sum += nums[high]` |
| **Evict Expired Item** | `del(nums[high - k])` | Removes element falling outside fixed span $K$ | $\mathcal{O}(1)$ step / $\mathcal{O}(N)$ total | `window_sum -= nums[high - k]` |
| **Contraction Step** | `remove(nums[low]); low += 1` | Shrinks left boundary until window invariant holds | $\mathcal{O}(1)$ amortized per item | `counts[s[low]] -= 1; low += 1` |
| **Window Length** | `high - low + 1` | Current contiguous span width | $\mathcal{O}(1)$ constant | `high - low + 1` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Sliding Window Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 5 & 6]
   │                                                 Exact Multi-Frequency / Budget
   │                                                     (LC #76, LC #424)
   │                                                            ▲
   │                                                            │
   │                                    [Archetype 2 & 4]       │
   │                              Variable Shortest / K-Distinct│
   │                                    (LC #209, LC #904)      │
   │                                            ▲               │
   │                    [Archetype 3]           │               │
   │               Variable Longest Unique      │               │
   │                      (LC #3)               │               │
   │                         ▲                  │               │
   │       [Archetype 1]     │                  │               │
   │     Fixed-Size Window   │                  │               │
   │     (LC #643, LC #1423) │                  │               │
   │             ▲           │                  │               │
   └─────────────┴───────────┴──────────────────┴───────────────┴───────────────────────►
              Phase 1     Phase 2            Phase 3         Phase 4
              (Fixed)    (Longest)          (Shortest)     (Multi-Freq)
              Gentle      Moderate           Moderate         Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Fixed-Size Window (LC #643, LC #1423):** Rigid boundary mechanics. Teaches static $K$ initialization, delta subtraction `nums[high - k]`, and complement window geometry ($N - K$).
2. **Phase 2: Variable Window Longest (LC #3, LC #904):** Elastic boundary. Shrink `low` while condition is INVALID; capture maximum span OUTSIDE the shrink loop.
3. **Phase 3: Variable Window Shortest (LC #209):** Inverted shrink condition. Shrink `low` while condition is VALID; capture minimum span INSIDE the shrink loop.
4. **Phase 4: Exact Multi-Frequency & Budget (LC #76, LC #424):** High-dimensional state tracking. Compares live window frequency against target demand using `have == need` matching.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Sliding Window Decision Tree
========================================================================================
[ Problem Prompt Involving Contiguous Subarrays / Substrings / Moving Spans ]
│
├── 1. Is window size K FIXED by problem statement?
│   ├── Need maximum / minimum sum or average of size K?
│   │   └── ➔ Archetype 1: Fixed-Size Window (LC #643, LC #1343)
│   └── Need picking K items from array extremities (head or tail)?
│       └── ➔ Archetype 1B: Fixed Complement Window (Total - Min Subarray N - K, LC #1423)
│
└── 2. Is window size VARIABLE (elastic)?
    │
    ├── Need LONGEST valid substring without duplicates?
    │   └── ➔ Archetype 2: Variable Window (Longest / Shrink while INVALID, LC #3)
    │
    ├── Need SHORTEST subarray whose sum reaches or exceeds target?
    │   └── ➔ Archetype 3: Variable Window (Shortest / Shrink while VALID, LC #209)
    │
    ├── Need at most K DISTINCT elements or types?
    │   └── ➔ Archetype 4: Frequency Map with Capacity Bound (LC #904)
    │
    ├── Need matching all characters from target string T (multi-frequency)?
    │   └── ➔ Archetype 5: Exact Multi-Frequency Match (LC #76)
    │
    └── Allowed up to K character replacements to make uniform string?
        └── ➔ Archetype 6: Operation Budget / Character Replacement (LC #424)
========================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanics | Shrink Condition | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1: Fixed Window** | "Subarray of length k", "max average of size k" | Rigid span $K$: Initialize sum of first $K$ items; slide with `+nums[high] - nums[high-k]`. | Never shrinks (fixed stride) | LC #643, LC #1343 |
| **1B: Fixed Complement** | "Cards from ends", "circular boundary pick" | Inverted geometry: Picking $K$ items from extremities $\equiv$ minimizing interior of size $N - K$. | Never shrinks (fixed $N - K$) | LC #1423 |
| **2: Variable Longest** | "Longest substring without repeating", "at most k distinct" | Expand `high` freely; shrink `low` **while state is INVALID**; record `max` span **after** shrink loop. | `while s[high] in seen:` | LC #3, LC #904 |
| **3: Variable Shortest** | "Minimum size subarray sum", "shortest subarray >= target" | Expand `high` to reach target; shrink `low` **while state is VALID**; record `min` span **inside** shrink loop. | `while current_sum >= target:` | LC #209 |
| **4: Exact Multi-Freq** | "Minimum window substring", "contains all characters of t" | Demand vs Supply: Track `have == need` character count matches; shrink `low` while valid. | `while matched == required:` | LC #76 |
| **5: Operation Budget** | "Longest repeating character replacement", "flip at most k" | Invariant: $(\text{length}) - \max(\text{freq}) \le k$. Shrink `low` when non-majority count exceeds $k$. | `while (len - max_f) > k:` | LC #424 |
| **🚫 Disqualification** | "Negative numbers in array", "non-contiguous subsequence" | Negative values break monotonicity (expanding window can decrease sum). Non-contiguous breaks spatial contiguity. | **Use Prefix Sum or Dynamic Programming** | LC #560, LC #300 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. Fixed-Size Window Delta Math
- **The Way:** To update the sum of a window of size $K$ in $\mathcal{O}(1)$ time, add the incoming element at `high` and subtract the departing element that was at `high - k`.
- **Formula:**
  $$\text{WindowSum}_{new} = \text{WindowSum}_{old} + \text{nums}[high] - \text{nums}[high - k]$$

### 2. Fixed Complement Window Geometry
- **The Way:** Maximizing the sum of $K$ elements taken from either end of an array is mathematically equivalent to subtracting the minimum sum subarray of size $N - K$ from the total sum.
- **Formula:**
  $$\text{MaxEndSum} = \sum_{i=0}^{N-1} \text{nums}[i] - \min_{\text{size } N-K}(\text{SubarraySum})$$

### 3. Variable Window: Longest Valid Span (Archetype A)
- **The Way:** Expand the window by advancing `high`. If adding `s[high]` violates the validity invariant, shrink from `low` until the window is valid again. Capture the maximum length after restoring validity.
- **Formula:**
  $$\text{while (state is INVALID): } \text{evict}(s[low]); \quad low \mathrel{+}= 1$$
  $$\text{max\_len} = \max(\text{max\_len}, high - low + 1)$$

### 4. Variable Window: Shortest Valid Span (Archetype B)
- **The Way:** Expand the window by advancing `high` until the condition is satisfied. Then, shrink from `low` as long as the condition remains satisfied to find the minimal valid span. Capture the minimum length inside the shrink loop.
- **Formula:**
  $$\text{while (state is VALID): } \text{min\_len} = \min(\text{min\_len}, high - low + 1); \quad \text{evict}(nums[low]); \quad low \mathrel{+}= 1$$

### 5. Multi-Frequency Exact Match (Supply vs Demand)
- **The Way:** Maintain a frequency map of target characters `target_counts`. Track `matched_chars` representing how many unique characters have satisfied their required frequency. The window is valid when `matched_chars == len(target_counts)`.
- **Formula:**
  $$\text{if } \text{window}[char] == \text{target}[char] \implies \text{matched} \mathrel{+}= 1$$
  $$\text{while } \text{matched} == \text{required}: \quad \text{record\_answer}(); \quad \text{evict}(s[low]); \quad low \mathrel{+}= 1$$

### 6. Operation Budget Constraint
- **The Way:** The number of characters that need to be replaced in the current window equals the total window length minus the count of the single most frequent character in that window.
- **Formula:**
  $$\text{Replacements Needed} = (high - low + 1) - \max_{c}(\text{freq}[c]) \le k$$

---

## 🐍 7. Code Templates

### Template 1: Fixed-Size Window (LC #643, LC #1343)
```python
def fixed_sliding_window(nums: list[int], k: int) -> int:
    """Computes maximum sum of any contiguous subarray of size k."""
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for high in range(k, len(nums)):
        window_sum += nums[high] - nums[high - k]
        max_sum = max(max_sum, window_sum)
    return max_sum
```

### Template 2: Fixed Complement Window (LC #1423)
```python
def max_score_from_ends(card_points: list[int], k: int) -> int:
    """Maximizes score from k extremity picks via total sum - min subarray (n - k)."""
    n = len(card_points)
    rem_len = n - k
    if rem_len == 0:
        return sum(card_points)
    current_window = sum(card_points[:rem_len])
    min_window = current_window
    for high in range(rem_len, n):
        current_window += card_points[high] - card_points[high - rem_len]
        min_window = min(min_window, current_window)
    return sum(card_points) - min_window
```

### Template 3: Variable Window Longest (LC #3, LC #904)
```python
def longest_unique_substr(s: str) -> int:
    """Finds length of longest contiguous substring without repeating characters."""
    seen = set()
    low = 0
    max_len = 0
    for high in range(len(s)):
        while s[high] in seen:
            seen.remove(s[low])
            low += 1
        seen.add(s[high])
        max_len = max(max_len, high - low + 1)
    return max_len
```

### Template 4: Variable Window Shortest (LC #209)
```python
def min_subarray_len(target: int, nums: list[int]) -> int:
    """Finds minimal length of contiguous subarray with sum >= target."""
    low = 0
    current_sum = 0
    min_len = float('inf')
    for high in range(len(nums)):
        current_sum += nums[high]
        while current_sum >= target:
            min_len = min(min_len, high - low + 1)
            current_sum -= nums[low]
            low += 1
    return min_len if min_len != float('inf') else 0
```

---

## 🔬 8. Python Memory Reality

```text
Title: Sliding Window State Representation & Hash Map Eviction
========================================================================================
1. Dict Size Bound: In frequency windowing (LC #904, LC #76), len(freq_map) only reflects
   distinct keys. When an item count drops to 0, it MUST be deleted via:
       del freq_map[key]
   Failing to delete leaves key with count 0 in dict, corrupting len(freq_map) > K checks!

2. String Slicing Copy Penalty:
   Writing s[low : high + 1] inside the loop allocates an O(K) new string copy in RAM.
   Doing this every iteration degrades an O(N) algorithm into an O(N * K) TLE disaster.
   Always track numerical coordinates (low, high) and slice ONCE at the return statement.

3. O(1) Max-Frequency Invariant (LC #424):
   You never need to re-scan the entire 26-character dictionary to find max_freq after
   shrinking. The global max_freq only matters when it GROWS; stale max_freq values
   cannot falsely trigger valid window expansions.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. The Phantom Eviction Trap (`high = 1` start)
- **Mistake:** In a variable sliding window, initializing `high = 1` before the loop and adding `nums[0]` beforehand.
- **Why It Fails:** Skipping `high = 0` in the loop breaks the intake-eviction symmetry. If `nums[0]` itself violates the invariant, the contraction loop never evaluates index 0 correctly.
- **10-Second Recall Fix:** Both pointers must start at index `0`. Always expand `high` from `0` to `N - 1`, integrating `nums[high]` at the start of each iteration.

### 2. The Coordinate Sum Bug vs Span Difference
- **Mistake:** When recording best window coordinates `(low, high)`, comparing window spans using `low + high < min_sum`.
- **Why It Fails:** The width of a window is the difference $(high - low)$, not the sum. Adding indices means windows positioned later in the array have artificially higher values, corrupting the minimum span search.
- **10-Second Recall Fix:** Always compare window spans using `high - low < min_span` (or `high - low + 1` for length).

### 3. The Multiplicity Flattening Bug (`dict.fromkeys`)
- **Mistake:** Using `dict.fromkeys(target_str, 0)` to initialize frequency maps when target string has repeated characters.
- **Why It Fails:** `fromkeys` creates a dictionary with unique keys, throwing away character multiplicities. For `t = "aa"`, it records `'a': 0`, losing the requirement that two `'a'`s are needed.
- **10-Second Recall Fix:** Always initialize target demand using `collections.Counter(target_str)`.

### 4. Premature Contraction Exit (`while all(v == 0)`)
- **Mistake:** Checking `if all(v == 0): break` inside a variable window shrink loop.
- **Why It Fails:** Scanning dictionary values with `all()` on every contraction costs $\mathcal{O}(|\Sigma|)$ per step, destroying linear runtime. Furthermore, exiting early stops the window from finding smaller valid sub-spans.
- **10-Second Recall Fix:** Use an integer counter `matched_chars` that increments when an item reaches target frequency, checking `while matched_chars == required_chars:`.

### 5. Floating-Point Division Precision Drift
- **Mistake:** In Maximum Average Subarray (LC #643) or Threshold Average (LC #1343), dividing by $K$ at every step (`window_sum / k >= threshold`).
- **Why It Fails:** Floating-point division introduces binary rounding errors (e.g. `2.9999999999999996 < 3.0`), failing strict inequality unit tests.
- **10-Second Recall Fix:** Multiply the target threshold by $K$ and compare pure integers: `window_sum >= threshold * k`. Divide by $k$ once at the very end.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Max Sum Subarray K** | Standard Anchor | [`01_max_sum_subarray_k.py`](../code/array_sliding_window/01_max_sum_subarray_k.py) | Archetype 1: Fixed Window | Initialize first $K$ sum, slide with $+nums[high] - nums[high-k]$. |
| **02** | **Max Average Subarray I** | LC #643 | [`02_lc_643_max_avg_subarray.py`](../code/array_sliding_window/02_lc_643_max_avg_subarray.py) | Archetype 1: Fixed Window | Track maximum sum as integer; divide by $k$ once at the end to prevent float drift. |
| **03** | **Subarrays Avg Threshold** | LC #1343 | [`03_num_subarrays_k_threshold.py`](../code/array_sliding_window/03_num_subarrays_k_threshold.py) | Archetype 1: Fixed Window | Multiply target threshold by $K$ ($\text{sum} \ge k \times \text{threshold}$) to eliminate float division. |
| **04** | **Max Points from Cards** | LC #1423 | [`04_lc1423_max_points_from_cards.py`](../code/array_sliding_window/04_lc1423_max_points_from_cards.py) | Archetype 1B: Fixed Complement | Max points from ends $\equiv$ Total Sum $-$ Minimum Subarray of fixed size $N - K$. |
| **05** | **Min Size Subarray Sum** | LC #209 | [`05_lc209_var_sliding_win.py`](../code/array_sliding_window/05_lc209_var_sliding_win.py) | Archetype 3: Variable Shortest | Expand `high`, shrink `while current_sum >= target`, capture `min` length inside loop. |
| **06** | **Fruit Into Baskets** | LC #904 | [`06_lc904_fruit_into_baskets.py`](../code/array_sliding_window/06_lc904_fruit_into_baskets.py) | Archetype 4: Capacity Bound | Frequency map tracking distinct keys; `del basket[key]` when count reaches 0; shrink while `len > 2`. |
| **07** | **Longest Unique Substr** | LC #3 | [`01_lc03_longest_substr_no_repeats.py`](../code/string_sliding_window/01_lc03_longest_substr_no_repeats.py) | Archetype 2: Variable Longest | Hash set tracking; shrink `while s[high] in seen`; capture `max` length after eviction. |
| **08** | **Min Window Substring** | LC #76 | [`02_lc76_min_window_substring.py`](../code/string_sliding_window/02_lc76_min_window_substring.py) | Archetype 5: Exact Multi-Freq | Target demand `Counter(t)` vs live window supply; shrink `while matched == required`; slice span at end. |
| **09** | **Char Replacement** | LC #424 | [`03_lc424_longest_repeating_character_replacement.py`](../code/string_sliding_window/03_lc424_longest_repeating_character_replacement.py) | Archetype 6: Operation Budget | Invariant: $(high - low + 1) - max\_freq \le k$; track `max_freq` in $\mathcal{O}(1)$; shrink `low` when budget exceeded. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Fixed-Size Sliding Window Guide](sliding_window/01_fixed_window.md):** Static window stride mechanics, complement geometry, and benchmark test harnesses.
- 📗 **[Variable-Size Sliding Window Guide](sliding_window/02_variable_window.md):** Elastic expansion vs contraction invariants, longest vs shortest capture conditions.
- 📕 **[Hard Multi-Frequency Sliding Window Guide](sliding_window/03_hard_multi_frequency.md):** High-dimensional demand counters, supply matching, and character replacement budgets.
