# 🪟 Sliding Window — Fixed-Size Window Invariants

> **Core Identity:** Contiguous subarrays of an exact predetermined size $K$.  
> **Master Anchor Problems:** [`01_max_sum_subarray_k.py`](../../code/array_sliding_window/01_max_sum_subarray_k.py) (Max Sum of Size K), [`02_lc_643_max_avg_subarray.py`](../../code/array_sliding_window/02_lc_643_max_avg_subarray.py) (LeetCode #643 — Maximum Average Subarray I), [`03_num_subarrays_k_threshold.py`](../../code/array_sliding_window/03_num_subarrays_k_threshold.py) (LeetCode #1343 — Avg $\ge$ Threshold), [`04_lc1423_max_points_from_cards.py`](../../code/array_sliding_window/04_lc1423_max_points_from_cards.py) (LeetCode #1423 — Maximum Points You Can Obtain from Cards).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 643 — Maximum Average Subarray I](https://youtu.be/56TxHMG0qhQ)** — Conveyor belt sliding window explanation.
- 🎥 **[NeetCode LeetCode 1423 — Maximum Points from Cards](https://youtu.be/TsA4Q_4mPog)** — Inverting the problem to find the minimum interior complement window of size $N - K$.

---

## 🌍 1. Physical Metaphor: The Supermarket Conveyor Belt

Imagine a grocery store conveyor belt passing under a scanner:
- The scanner window holds exactly **`$K = 3$`** items at a time.
- When item #4 enters the window on the right, item #1 falls off the window on the left.
- You never re-scan all 3 items from scratch ($O(K)$)! You simply add the new price and subtract the old price in $O(1)$ constant time.

```text
Title: Fixed Window Conveyor Belt ($K = 3$)

[ 2,  1,  5,  1,  3,  2 ]
 └─────┬─────┘
   Initial Window ($O(K)$)

[ 2,  1,  5,  1,  3,  2 ]
      └─────┬─────┘
   Slide: +nums[3] (1) - nums[0] (2) in $O(1)$!
```

---

## ⚡ 2. Python Code Blueprints

### Standard Fixed Window (LeetCode #643)
```python
def findMaxAverage(nums: list[int], k: int) -> float:
    # 1. Initialize first K elements
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # 2. Slide from index K to N-1
    for high in range(k, len(nums)):
        window_sum += nums[high] - nums[high - k]
        max_sum = max(max_sum, window_sum)
        
    # 3. Divide once at the end to prevent floating-point drift
    return max_sum / k
```

### Complement Window Inversion (LeetCode #1423)
```python
def maxScore(cardPoints: list[int], k: int) -> int:
    n = len(cardPoints)
    window_size = n - k
    
    if window_size == 0:
        return sum(cardPoints)
        
    window_sum = sum(cardPoints[:window_size])
    min_window = window_sum
    
    for i in range(window_size, n):
        window_sum += cardPoints[i] - cardPoints[i - window_size]
        min_window = min(min_window, window_sum)
        
    return sum(cardPoints) - min_window
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Fixed Window Practice

1. Floating-Point Precision Loss in Average Threshold:
   - Mistake: Checking `if window_sum / k >= threshold:` inside the loop.
   - Why it fails: Floating-point division accumulates rounding errors (e.g., 3.9999999999999996 < 4).
   - Correct: Multiply threshold by K to stay in pure integer arithmetic: `if window_sum >= threshold * k:`.

2. The Outer Ends Dilemma (LC #1423):
   - Intuition trap: Trying to greedily pick from the left or right ends one card at a time.
   - Mathematical Reality: Taking K cards from both ends leaves a contiguous unselected window of size N - K in the middle. Minimizing the middle contiguous slice maximizes the selected cards!
```
