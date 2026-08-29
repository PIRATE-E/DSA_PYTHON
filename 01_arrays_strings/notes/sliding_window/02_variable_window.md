# 🪟 Sliding Window — Variable-Size Window Archetypes

> **Core Identity:** Contiguous subarrays where the window expands dynamically until a condition is broken/met, then shrinks from the left.  
> **Master Anchor Problems:** [`05_lc209_var_sliding_win.py`](../../code/array_sliding_window/05_lc209_var_sliding_win.py) (LeetCode #209 — Shortest Subarray Sum $\ge S$), [`06_lc904_fruit_into_baskets.py`](../../code/array_sliding_window/06_lc904_fruit_into_baskets.py) (LeetCode #904 — At Most $K=2$ Distinct Fruit Baskets), [`01_lc03_longest_substr_no_repeats.py`](../../code/string_sliding_window/01_lc03_longest_substr_no_repeats.py) (LeetCode #3 — Longest Substring Without Repeating Characters), [`03_lc424_longest_repeating_character_replacement.py`](../../code/string_sliding_window/03_lc424_longest_repeating_character_replacement.py) (LeetCode #424 — Longest Repeating Character Replacement).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 3 — Longest Substring Without Repeating Characters](https://youtu.be/wiGpQwVHdE0)** — Visual HashSet variable sliding window walkthrough.
- 🎥 **[NeetCode LeetCode 209 — Minimum Size Subarray Sum](https://youtu.be/aYqYMIJMr44)** — Dynamic shrinking condition for shortest window.
- 🎥 **[NeetCode LeetCode 904 — Fruit Into Baskets](https://youtu.be/yYtaV0G3mWQ)** — Frequency map tracking at most $K$ distinct elements.
- 🎥 **[NeetCode LeetCode 424 — Longest Repeating Character Replacement](https://youtu.be/gqXU1UyA8pk)** — Operation budget window invariant: $(high - low + 1) - max\_freq \le k$.

---

## 🌍 1. Physical Metaphor: The Caterpillar / Accordion

Imagine a caterpillar moving forward:
- The head (`high`) stretches forward to consume new food.
- When its belly is overfilled (condition becomes invalid), the tail (`low`) contracts forward to restore balance.
- **Archetype A (Find Longest):** Expand as far as possible; shrink only when illegal; measure valid span *after* contraction.
- **Archetype B (Find Shortest):** Expand until goal is satisfied; aggressively shrink while still satisfying goal; measure valid span *inside* contraction loop!

```text
Title: Variable Window Two Archetypes

Archetype A: Longest Window (LC #3, LC #904, LC #424)
  Expand 'high' -> If window becomes INVALID -> Shrink 'low' until VALID -> Record max_len!
  (max_len is recorded OUTSIDE the while loop)

Archetype B: Shortest Window (LC #209)
  Expand 'high' -> When window becomes VALID -> Record min_len & Shrink 'low' while VALID!
  (min_len is recorded INSIDE the while loop)
```

---

## ⚡ 2. Python Code Blueprints

### Archetype A: Longest Substring Without Repeats (LeetCode #3)
```python
def lengthOfLongestSubstring(s: str) -> int:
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

### Archetype B: Shortest Subarray Sum $\ge S$ (LeetCode #209)
```python
def minSubArrayLen(target: int, nums: list[int]) -> int:
    low = 0
    current_sum = 0
    min_len = float('inf')
    
    for high in range(len(nums)):
        current_sum += nums[high]
        
        while current_sum >= target:
            min_len = min(min_len, high - low + 1)
            current_sum -= nums[low]
            low += 1
            
    return 0 if min_len == float('inf') else min_len
```

### Operation Budget: Character Replacement (LeetCode #424)
```python
def characterReplacement(s: str, k: int) -> int:
    counts = {}
    low = 0
    max_freq = 0
    max_len = 0
    
    for high in range(len(s)):
        counts[s[high]] = counts.get(s[high], 0) + 1
        max_freq = max(max_freq, counts[s[high]])
        
        # Shrink if characters to replace exceed budget k
        while (high - low + 1) - max_freq > k:
            counts[s[low]] -= 1
            low += 1
            
        max_len = max(max_len, high - low + 1)
        
    return max_len
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Variable Window Practice

1. The Phantom Eviction Trap (Initializing high = 1):
   - Mistake: Starting `high = 1` before entering the loop.
   - Why it fails: Bypasses element 0 from being properly registered in the sum/frequency map, causing premature evictions. Both pointers MUST start at index 0.

2. Recording Position Inversion (Inside vs Outside While Loop):
   - For Longest Window: Update `max_len = max(max_len, high - low + 1)` OUTSIDE the while loop (after the window is guaranteed valid).
   - For Shortest Window: Update `min_len = min(min_len, high - low + 1)` INSIDE the while loop (while the window is still valid before shrinking).

3. The Frequency Map Deletion Bug (LC #904 Fruit Baskets):
   - Mistake: Decrementing `basket[fruit] -= 1` without deleting the key.
   - Why it fails: `len(basket)` still counts keys with value 0!
   - Correct: `if basket[fruit] == 0: del basket[fruit]` so `len(basket) <= 2` works.
```
