# 🧮 Prefix Sum Variation 1 — Target Sum $K$

> **Core Identity:** Contiguous subarray problems where the sum of elements inside the window must equal an exact target integer $K$. Allows positive numbers, negative numbers, and zeros.  
> **Master Anchor Problems:** [`01_lc560_subarray_sum_equals_k.py`](../../code/array_prefix_sum/01_lc560_subarray_sum_equals_k.py) (LeetCode #560 — Type A: Count), [`02_lc325_longest_subarray_sum_k.py`](../../code/array_prefix_sum/02_lc325_longest_subarray_sum_k.py) (LeetCode #325 — Type B: Longest Length).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 560 — Subarray Sum Equals K](https://youtu.be/fFVZt-6sGyY)** — Visual walkthrough of why hash map lookup solves negative numbers where sliding window fails.
- 🎥 **[NeetCode LeetCode 325 — Maximum Size Subarray Sum Equals K](https://youtu.be/XTwB_Tkgq04)** — Step-by-step earliest-index preservation and span maximization.

---

## 🌍 1. Physical Metaphor: The Tape Measure & Rope Cutting

Imagine a tape measure stretched out from mile marker 0:
- You stand at mile marker **`15`** (`current_sum`).
- You need a segment of rope of exact length **`$K = 6$`**.
- You look over your shoulder: *"Did I pass mile marker `15 - 6 = 9` in the past?"*
- If yes, cutting the rope from marker 9 to marker 15 leaves a piece of exact length **6**!

```text
Mile 0 ──────────────────── Mile 9 ──────────────────── Mile 15 (Current)
                          └────────── $K = 6$ ──────────┘
```

---

## 🎯 2. The Core Geometric Equation & Key Bifurcation

For any contiguous subarray from index $i$ to index $j$:
$$\text{Sum}(i \dots j) = \text{Prefix}[j] - \text{Prefix}[i-1]$$

We want this sum to equal $K$:
$$\text{Prefix}[j] - \text{Prefix}[i-1] = K \iff \mathbf{\text{Prefix}[i-1] = \text{Prefix}[j] - K}$$

### Target Matrix Key Bifurcation:
- **Target Value:** $K$ (Non-zero).
- **Lookup Key:** `current_sum - K` (Look for the start of the rope).
- **Storage Key:** `current_sum` (Record where I am right now).
- **Key Relationship:** **TWO DIFFERENT KEYS** ($\text{Lookup Key} \ne \text{Storage Key}$).

---

## ⚡ 3. The Type A vs Type B Split

```text
Title: The Fork in the Road for Target Sum K

                            [ Subarray Sum Equals K ]
                                        │
                 ┌──────────────────────┴──────────────────────┐
                 ▼                                             ▼
       [ Type A: "HOW MANY?" ]                       [ Type B: "HOW LONG?" ]
       Count total subarrays                         Find maximum span length
       Map stores: Frequency                         Map stores: Earliest Index
       Base case: {0: 1}                             Base case: {0: -1}
       Map update: ALWAYS increment                  Map update: NEVER overwrite (.setdefault)
       LeetCode #560                                 LeetCode #325
```

---

## 🏗️ 4. Implementations & Templates

### Type A: Count Subarrays (LeetCode #560)
```python
def subarraySum(nums: list[int], k: int) -> int:
    prefix_map = {0: 1}  # Base case: sum 0 seen 1 time before index 0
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

### Type B: Longest Subarray Span (LeetCode #325)
```python
def maxSubArrayLen(nums: list[int], k: int) -> int:
    prefix_map = {0: -1}  # Base case: sum 0 at coordinate -1
    current_sum = 0
    max_len = 0
    
    for inx, num in enumerate(nums):
        current_sum += num
        needed = current_sum - k
        
        if (old_inx := prefix_map.get(needed)) is not None:
            max_len = max(max_len, inx - old_inx)
            
        # Never overwrite earliest arrival!
        prefix_map.setdefault(current_sum, inx)
        
    return max_len
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Variation 1 Practice

1. The Walrus Precedence Trap:
   - Mistake: Writing `if (val := map.get(needed, 0) != 0):`
   - Why it fails: `!=` binds tighter than `:=`. Assigns boolean True to `val` instead of the index/count!
   - Correct: `if (val := map.get(needed)) is not None:` or `if needed in map:`

2. Overwriting the Earliest Index in Type B:
   - Mistake: Writing `prefix_map[current_sum] = inx` inside a "Longest Subarray" problem.
   - Why it fails: Overwrites older indices with recent ones, shrinking the distance `inx - old_inx`.
   - Correct: Use `prefix_map.setdefault(current_sum, inx)` to preserve the leftmost coordinate.

3. Base Case Inversion Trap:
   - Mistake: Using `{0: -1}` for Count problems or `{0: 1}` for Length problems.
   - Rule: Count asks "how many" -> count starts at 1 (`{0: 1}`). Length asks "where" -> index starts at -1 (`{0: -1}`).
```
