# 🧮 Prefix Sum Variation 3 — Modulo Remainder Arithmetic & Divisibility

> **Core Identity:** Contiguous subarray problems involving divisibility ($P[j] - P[i-1] \pmod K == 0$), multiples of $K$, or removing the shortest excess slice.  
> **Master Anchor Problems:** [`05_lc974_subarray_sums_divisible_by_k.py`](../../code/array_prefix_sum/05_lc974_subarray_sums_divisible_by_k.py) (LeetCode #974 — Flavor A: Count), [`06_lc523_continuous_subarray_sum.py`](../../code/array_prefix_sum/06_lc523_continuous_subarray_sum.py) (LeetCode #523 — Flavor B: Length $\ge 2$), [`07_lc1590_make_sum_divisible_by_p.py`](../../code/array_prefix_sum/07_lc1590_make_sum_divisible_by_p.py) (LeetCode #1590 — Flavor C: Shortest Removal).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 974 — Subarray Sums Divisible by K](https://youtu.be/bcXduNCkGVM)** — Visual modular arithmetic proof of remainder frequency counting.
- 🎥 **[NeetCode LeetCode 523 — Continuous Subarray Sum](https://youtu.be/OKcrLfR-8mE)** — Remainder earliest-index tracking and length $\ge 2$ guard.
- 🎥 **[NeetCode LeetCode 1590 — Make Sum Divisible by P](https://youtu.be/709iO1e_s3U)** — Target remainder derivation and why Type C requires always overwriting the latest index.

---

## 🌍 1. The Core Remainder Congruence Theorem & Cash Register Metaphor

If two prefix sums produce the exact same remainder when divided by $K$, the slice between them is an exact multiple of $K$:
$$\text{Prefix}[j] \pmod K = \text{Prefix}[i-1] \pmod K \iff (\text{Prefix}[j] - \text{Prefix}[i-1]) \pmod K = 0$$

### The Cash Register Analogy
- At 10:00 AM you have **`$17`** ($3 \times 5 + \mathbf{2}$).
- At 2:00 PM you have **`$32`** ($6 \times 5 + \mathbf{2}$).
- Money made in between: $\$32 - \$17 = \mathbf{\$15}$ (an exact multiple of 5!).
- Because both moments left behind the same **`$2`** loose change, the change canceled out, leaving pure $5 bills.

---

## ⚡ 2. Universal Target & Key Matrix (Why Keys Split or Stay the Same)

```text
Title: Universal Target Matrix — Why Keys Split or Stay the Same

Problem Type          Target Desired in Slice     Lookup Formula            Storage Key      Key Relationship
─────────────────────────────────────────────────────────────────────────────────────────────────────────────
LC #560 (Sum = K)     Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #325 (Longest K)   Target = K (Non-zero)       current_sum - K           current_sum      TWO KEYS (Different)
LC #525 (Equal 0/1)   Target = 0 (Zero Balance)   current_sum - 0           current_sum      SAME KEY  (Identical)
LC #974 (Count Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #523 (Valid Div)   Target Rem = 0 (Divisible)  current_rem - 0           current_rem      SAME KEY  (Identical)
LC #1590 (Remove T)   Target Rem = T (Excess)     (current_rem - T) % p     current_rem      TWO KEYS (Different)
```

> **💡 The Key Rule:** When the slice target is `0`, $\text{Current} - 0 = \text{Current}$ (Lookup Key = Storage Key). When the slice target is $T \ne 0$, $\text{Current} - T \ne \text{Current}$ (Lookup Key $\ne$ Storage Key)!

---

## 🏗️ 3. The 3 Canonical Flavors of Variation 3

---

### Flavor A: Count Subarrays Divisible by $K$ (LeetCode #974)
- **Question Asked:** *"How many subarrays have a sum divisible by K?"*
- **Map Value:** **Frequency Count** (how many times remainder occurred).
- **Base Case:** `{0: 1}` (Remainder 0 occurred once before index 0).
- **Code Blueprint:**
```python
def subarraysDivByK(nums: list[int], k: int) -> int:
    prefix_map = {0: 1}
    current_sum = 0
    total_count = 0
    
    for num in nums:
        current_sum += num
        current_rem = current_sum % k
        
        # Add past frequency of this exact remainder
        if current_rem in prefix_map:
            total_count += prefix_map[current_rem]
            
        # Increment frequency
        prefix_map[current_rem] = prefix_map.get(current_rem, 0) + 1
        
    return total_count
```

---

### Flavor B: Validate Subarray Size $\ge 2$ with Sum Divisible by $K$ (LeetCode #523)
- **Question Asked:** *"Is there a subarray of length at least 2 whose sum is a multiple of K?"*
- **Map Value:** **Earliest Seen Index** (never overwrite!).
- **Base Case:** `{0: -1}` (Remainder 0 at virtual index -1).
- **Code Blueprint:**
```python
def checkSubarraySum(nums: list[int], k: int) -> bool:
    prefix_map = {0: -1}
    current_sum = 0
    
    for inx, num in enumerate(nums):
        current_sum += num
        current_rem = current_sum % k
        
        if (old_inx := prefix_map.get(current_rem)) is not None:
            # Check length >= 2
            if inx - old_inx >= 2:
                return True
        else:
            # Never overwrite earliest index!
            prefix_map[current_rem] = inx
            
    return False
```

---

### Flavor C: Shortest Subarray Removal to Make Sum Divisible by $P$ (LeetCode #1590)
- **Question Asked:** *"Remove the shortest subarray so the remaining sum is divisible by P."*
- **Target Remainder:** $T = \text{TotalSum} \pmod P$ (the excess trash to remove).
- **Lookup Formula:** `needed_rem = (current_rem - T) % p`.
- **Map Value:** **Latest Seen Index** (ALWAYS overwrite!).
- **Base Case:** `{0: -1}`.
- **Code Blueprint:**
```python
def minSubarray(nums: list[int], p: int) -> int:
    t_mod = sum(nums) % p
    if t_mod == 0:
        return 0
        
    prefix_map = {0: -1}
    current_sum = 0
    min_len = len(nums)
    
    for inx, num in enumerate(nums):
        current_sum += num
        current_rem = current_sum % p
        needed_rem = (current_rem - t_mod) % p
        
        # 1. Lookup needed remainder
        if (old_inx := prefix_map.get(needed_rem)) is not None:
            min_len = min(min_len, inx - old_inx)
            
        # 2. Store current remainder (ALWAYS OVERWRITE for shortest span!)
        prefix_map[current_rem] = inx
        
    return min_len if min_len < len(nums) else -1
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Variation 3 Practice

1. The Index 0 Truthiness Bug (LC #1590):
   - Mistake: Writing `if (prev_inx := prefix_rem_map.get(...)) and ...:`
   - Why it fails: In Python, `0` is falsy (`bool(0) == False`). When a match was stored at index 0, the check evaluates to False, silently skipping valid matches!
   - Correct: Always use explicit identity check: `if (prev_inx := prefix_rem_map.get(...)) is not None:`

2. Storing the Lookup Key instead of Storage Key:
   - Mistake: Writing `prefix_map[(current_sum - t_mod) % p] = inx`
   - Why it fails: Conflates the lookup key with the storage key. Future elements will calculate their own different lookup keys and never find this coordinate.
   - Correct: Store `current_rem = current_sum % p`, lookup `needed_rem = (current_rem - t_mod) % p`.

3. Overwriting in Longest vs Shortest:
   - For Longest (LC #523): NEVER overwrite (`else: prefix_map[rem] = inx`) to maximize span `inx - old_inx`.
   - For Shortest (LC #1590): ALWAYS overwrite (`prefix_map[rem] = inx`) to bring the left boundary as close as possible.

4. Whole Array Removal Guard:
   - Rule: The problem forbids removing the entire array. If `min_len == len(nums)`, you must return -1!
```
