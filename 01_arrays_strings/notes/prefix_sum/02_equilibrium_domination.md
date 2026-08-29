# 🧮 Prefix Sum Variation 2 — Equilibrium & Majority Domination

> **Core Identity:** Two-category balance problems (Equal 0s and 1s, Equal Evens/Odds, Equal Vowels/Consonants) or Strict Domination where one category outnumbers another ($\text{sum} > 0$).  
> **Master Anchor Problems:** [`03_lc525_contiguous_array.py`](../../code/array_prefix_sum/03_lc525_contiguous_array.py) (LeetCode #525 — Equal 0s and 1s), [`04_lc1124_longest_well_performing_interval.py`](../../code/array_prefix_sum/04_lc1124_longest_well_performing_interval.py) (LeetCode #1124 — Majority Domination / Longest Well-Performing Interval).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 525 — Contiguous Array](https://youtu.be/agB1LyObTzc)** — Visual explanation of the $+1 / -1$ balance transformation and $\{0: -1\}$ initialization.
- 🎥 **[In-Depth LeetCode 1124 — Longest Well-Performing Interval](https://youtu.be/9k_v_vL1124)** — Continuous step-ladder property proof ($\pm 1$ delta) and why looking up $\text{sum} - 1$ is mathematically optimal.

---

## 🌍 1. Physical Metaphor: The Tug-of-War Scoreboard

Imagine a tug-of-war match between Team Red (+1) and Team Blue (-1):
- **Equilibrium ($K = 0$):** If the scoreboard reads **`+3`** at Minute 2 and reads **`+3`** again at Minute 8, the net score made during minutes 3–8 is exactly **`0`** (perfect balance of Red and Blue!).
- **Domination ($\text{Score} > 0$):** If your current score is **`-2`**, you need a slice that is net **`+1`** in your favor. So you look back for the earliest time the team stood at **`-3`**. Chopping away that $-3$ deficit turns your current $-2$ into a net $+1$ victory!

---

## 🎯 2. The Two-Team Scoring Transformation

When an interview question asks to balance two opposing categories:
1. Assign **Team A** a score of **`+1`**.
2. Assign **Team B** a score of **`-1`**.
3. A balanced slice has a net score of **`0`** ($K = 0$).

```text
Title: Transforming Diverse Categories into Two-Team Scores (+1 / -1)

Category A (+1)                 Category B (-1)               Anchor Problem
──────────────────────────────────────────────────────────────────────────────────
Element is 1                    Element is 0                  LC #525 (Contiguous Array)
Number is Even                  Number is Odd                 Parity Balance
Letter is Vowel                 Letter is Consonant           String Vowel Balance
Tiring Day (Hours > 8)          Normal Day (Hours <= 8)       LC #1124 (Domination)
```

---

## ⚡ 3. Equal Balance vs Majority Domination

### Part A: Equal Balance ($K = 0$, LeetCode #525)
- Because target is $0$, `needed = current_sum - 0 = current_sum`.
- **Target Matrix Relationship:** **SAME KEY** ($\text{Lookup Key} == \text{Storage Key}$).
- **Code Blueprint:**
```python
def findMaxLength(nums: list[int]) -> int:
    prefix_map = {0: -1}
    current_sum = 0
    max_len = 0
    
    for inx, num in enumerate(nums):
        current_sum += (1 if num == 1 else -1)
        
        if (old_inx := prefix_map.get(current_sum)) is not None:
            max_len = max(max_len, inx - old_inx)
        else:
            prefix_map[current_sum] = inx
            
    return max_len
```

---

### Part B: Majority Domination ($\text{Sum} > 0$, LeetCode #1124)
- **Scenario 1 (`current_sum > 0`):** Total victory from Day 1 $\rightarrow$ `max_len = inx + 1` (no need to slice anything off!).
- **Scenario 2 (`current_sum <= 0`):** Cut the deficit by looking up `current_sum - 1`.
- **Target Matrix Relationship:** When `sum <= 0`, **TWO DIFFERENT KEYS** (`lookup = current_sum - 1`, `store = current_sum`).
- **Code Blueprint:**
```python
def longestWPI(hours: list[int]) -> int:
    prefix_map = {0: -1}
    current_sum = 0
    max_len = 0
    
    for inx, h in enumerate(hours):
        current_sum += (1 if h > 8 else -1)
        
        if current_sum > 0:
            max_len = inx + 1
        else:
            if (old_inx := prefix_map.get(current_sum - 1)) is not None:
                max_len = max(max_len, inx - old_inx)
            # Never overwrite!
            prefix_map.setdefault(current_sum, inx)
            
    return max_len
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Variation 2 Practice

1. Inefficient Slice Search when `current_sum > 0`:
   - Mistake: Searching the map for `current_sum - 1` even when `current_sum > 0`.
   - Why it fails: If the running sum is already > 0, the entire array from index 0 to current index `inx` has strictly more good days than bad days! The maximum span is immediately `inx + 1`.

2. The Continuous Step-Ladder Invariant (LC #1124):
   - Intuition trap: Wondering if we should search for `current_sum - 2` or `current_sum - 3`.
   - Mathematical Reality: Running sums change by exactly +1 or -1 on each step. To reach a deficit of -2, the sum MUST have passed through -1 first at an earlier index. Therefore, `current_sum - 1` will ALWAYS be found at a strictly earlier coordinate than `current_sum - 2`, maximizing span length!

3. Preserving the Earliest Arrival:
   - Mistake: Using unconditional assignment `prefix_map[current_sum] = inx`.
   - Correct: Always use `prefix_map.setdefault(current_sum, inx)` to preserve the leftmost appearance of every score.
```
