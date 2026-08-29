# 🪟 Sliding Window — Hard Multi-Frequency Matching

> **Core Identity:** Finding the minimum window substring containing all target characters in required multiplicities.  
> **Master Anchor Problem:** [`02_lc76_min_window_substring.py`](../../code/string_sliding_window/02_lc76_min_window_substring.py) (LeetCode #76 — Minimum Window Substring - Hard Boss).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 76 — Minimum Window Substring](https://youtu.be/jSto0O4AJbM)** — Multi-frequency matching invariant using `formed` and `required` counters.

---

## 🌍 1. Physical Metaphor: The Shopping List & Grocery Cart

Imagine shopping with an exact grocery list `t = "AAB"`:
- **Shopping List (Demand):** 2 Apples (`'A'`), 1 Banana (`'B'`). Total unique items required = **2** (`required = 2`).
- As you push your cart (`high`), you collect items.
- When your cart holds 2 Apples, you tick off Apple (`formed += 1`).
- When your cart holds 1 Banana, you tick off Banana (`formed += 1`).
- When `formed == required` (**Cart is Valid**), you stop walking and start discarding unnecessary junk from the back of the cart (`low += 1`) to find the lightest, shortest cart that still fulfills the grocery list!

```text
Title: Multi-Frequency Window Expansion & Shrink

Target: "ABC" -> target_counts = {'A': 1, 'B': 1, 'C': 1}, required = 3

Window expands: 'A' added (formed = 1) -> 'D' added -> 'O' added -> 'B' added (formed = 2) -> 'E' added -> 'C' added (formed = 3 == required!)
Window is VALID -> Shrink 'low' from left to find MINIMUM valid span!
```

---

## ⚡ 2. Python Code Blueprint

```python
from collections import Counter

def minWindow(s: str, t: str) -> str:
    if not s or not t:
        return ""
        
    t_counts = Counter(t)
    required = len(t_counts)
    window_counts = {}
    
    formed = 0
    low = 0
    ans = (float('inf'), None, None)  # (length, low, high)
    
    for high in range(len(s)):
        char = s[high]
        window_counts[char] = window_counts.get(char, 0) + 1
        
        # Check if current character satisfies target multiplicity
        if char in t_counts and window_counts[char] == t_counts[char]:
            formed += 1
            
        # Shrink from left while window is valid
        while low <= high and formed == required:
            if high - low + 1 < ans[0]:
                ans = (high - low + 1, low, high)
                
            left_char = s[low]
            window_counts[left_char] -= 1
            if left_char in t_counts and window_counts[left_char] < t_counts[left_char]:
                formed -= 1
            low += 1
            
    return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Hard Multi-Frequency Practice

1. The Coordinate Sum Bug vs Span Difference:
   - Mistake: Comparing best windows with `sum(coordinates)` (i.e. `low + high < best_sum`).
   - Why it fails: As the window moves deeper into the array, larger index values inflate the sum, falsely making early long windows look smaller than later tight windows!
   - Correct: Always compare span length: `high - low + 1 < best_len`.

2. The Multiplicity Flattening Bug (`dict.fromkeys`):
   - Mistake: Initializing target with `dict.fromkeys(t, 0)`.
   - Why it fails: Collapses duplicate characters like `t = "AAB"` into count 0, losing track of how many copies are required. Always use `Counter(t)`.

3. Premature Contraction Exit:
   - Mistake: Checking `if all(v == 0)` inside the contraction loop.
   - Why it fails: You intentionally decrement counts below target to break validity and exit the while loop. Use `formed == required` to gate the while loop, and return based on `ans[0] == float('inf')` at the end.
```
