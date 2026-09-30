# 🏎️ Sliding Window Maximum (LeetCode #239) — Archetype 7: Monotonic Deque

> **Problem Focus:** Return the maximum element for every sliding window of size $k$ as it moves across an integer array from left to right.  
> **Difficulty:** Hard | **Complexity Target:** $\mathcal{O}(N)$ Time, $\mathcal{O}(K)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted (Optimal $\mathcal{O}(N)$ Time, $\mathcal{O}(K)$ Auxiliary Space)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Sliding Window Maximum - Monotonic Deque - Leetcode 239 - Python](https://www.youtube.com/watch?v=DfljaUwZsOk) — Visual derivation of double-ended pruning and why amortized deque operations run in $\mathcal{O}(N)$ time.
- 🎥 **Striver (take U forward):** [Sliding Window Maximum](https://takeuforward.org/) — Monotonic Deque index storage and boundary eviction mechanics.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **High-Frequency Trading & Market Spike Detection:**
  In algorithmic financial engines, trading bots detect moving volatility spikes over a sliding time window (such as the peak price over the last 100 milliseconds). Recomputing the maximum in $\mathcal{O}(K)$ per tick causes lag during market crashes. A Monotonic Deque provides the exact peak in $\mathcal{O}(1)$ time per tick.
- **Physical Metaphor (The Younger & Stronger Rookie Rule):**
  Imagine a sports team roster with a fixed maximum tenure of $k$ years. If an incoming rookie arrives who is both **younger** (will stay on the team longer before aging out) and **stronger** (higher performance value) than an older veteran, the older veteran can *never* be the team MVP again while the rookie is present! The older, weaker players are immediately cut from the back of the roster.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. Why a Heap Fails Linear Time ($\mathcal{O}(N \log K)$)
A standard Max-Heap can track the maximum element, but deleting an element that slides outside the left of the window requires $\mathcal{O}(K)$ searching or $\mathcal{O}(\log K)$ lazy removal, totaling $\mathcal{O}(N \log K)$. A Monotonic Deque achieves true linear $\mathcal{O}(N)$ time.

---

### 2. Why We Must Store INDICES, Not Raw Values
If we only store numbers in the deque, we cannot determine whether the maximum element currently at the front (`deque[0]`) has fallen outside the active window $[i - k + 1, \, i]$.
- **Window Expiration Check:**
  $$\text{if } \text{deque}[0] < i - k + 1 \implies \text{deque}.\text{popleft}()$$
Storing indices gives us both the value (`nums[deque[0]]`) and its exact position in the stream.

---

### 3. Bidirectional Pruning Mechanics
A double-ended queue (`collections.deque`) supports eviction from both ends:

1. **Rear Eviction (Monotonic Maintenance):**
   Before inserting index $i$, evict all indices from the back whose values are $\le \text{nums}[i]$:
   $$\text{while } Q \text{ and } \text{nums}[Q[-1]] \le \text{nums}[i] \implies Q.\text{pop}()$$
   *(Ensures values in the deque are strictly monotonically decreasing from front to back).*

2. **Front Eviction (Window Expiration):**
   If the oldest index at the front has aged out of the active window:
   $$\text{if } Q[0] < i - k + 1 \implies Q.\text{popleft}()$$

3. **Current Maximum Extraction:**
   Once $i \ge k - 1$ (the first window of size $k$ is formed):
   $$\text{result}.\text{append}(\text{nums}[Q[0]])$$

---

## 👁️ Visual Model & ASCII State Trace

```text
Input: nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3
Sliding Window: [i - k + 1, i]

Index 0 (val = 1):
  Deque is empty -> Append index 0.
  Deque (indices): [0] (vals: [1])
  i < k - 1 (0 < 2) -> No result recorded yet.

Index 1 (val = 3):
  nums[0] (1) <= nums[1] (3) -> Pop index 0 from back!
  Append index 1.
  Deque (indices): [1] (vals: [3])
  i < k - 1 (1 < 2) -> No result recorded yet.

Index 2 (val = -1):
  nums[2] (-1) < nums[1] (3) -> Append index 2.
  Deque (indices): [1, 2] (vals: [3, -1])
  i >= k - 1 (2 >= 2) -> Window complete: [1, 3, -1]. Max is nums[deque[0]] = 3!
  Result: [3]

Index 3 (val = -3):
  nums[3] (-3) < nums[2] (-1) -> Append index 3.
  Deque (indices): [1, 2, 3] (vals: [3, -1, -3])
  Check front expiry: deque[0] is 1. Window start is 3 - 3 + 1 = 1. Valid!
  Result: [3, 3]

Index 4 (val = 5):
  nums[3] (-3) <= 5 -> Pop index 3!
  nums[2] (-1) <= 5 -> Pop index 2!
  nums[1] (3)  <= 5 -> Pop index 1!
  Append index 4.
  Deque (indices): [4] (vals: [5])
  Result: [3, 3, 5]

Index 5 (val = 3):
  nums[5] (3) < nums[4] (5) -> Append index 5.
  Deque (indices): [4, 5] (vals: [5, 3])
  Window start: 5 - 3 + 1 = 3. deque[0]=4 >= 3. Valid!
  Result: [3, 3, 5, 5]

Index 6 (val = 6):
  nums[5] (3) <= 6 -> Pop index 5!
  nums[4] (5) <= 6 -> Pop index 4!
  Append index 6.
  Deque (indices): [6] (vals: [6])
  Result: [3, 3, 5, 5, 6]

Index 7 (val = 7):
  nums[6] (6) <= 7 -> Pop index 6!
  Append index 7.
  Deque (indices): [7] (vals: [7])
  Result: [3, 3, 5, 5, 6, 7]
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** Strictly $\mathcal{O}(N)$ linear time.
  Each array index is pushed to the deque exactly once and popped from the deque at most once (either from the rear during monotonic pruning or from the front during window expiry). Total operations across $N$ elements $\le 2N$.
- **Space Complexity:** $\mathcal{O}(K)$ auxiliary memory for the deque, which holds at most $K$ indices at any time, plus $\mathcal{O}(N - K + 1)$ for the output list.

---

## ⚠️ The Learner Pitfall Archive

### 1. Storing Raw Values Instead of Array Indices
- **Trap:** Pushing `nums[i]` into the deque instead of index `i`.
- **Root Cause:** When values slide out of the window, you have no way to know whether `deque[0]` represents an element that arrived recently or an element that arrived $k+1$ steps ago.
- **Correct Invariant:** Always store array indices in the deque. Access values dynamically via `nums[deque[0]]`.

### 2. Using `<` instead of `<=` During Back-Pruning
- **Trap:** Writing `while q and nums[q[-1]] < nums[i]: q.pop()`.
- **Root Cause:** If duplicate values appear (e.g., `[4, 4, 4]`), strictly using `<` leaves older duplicates in the deque. Since the newest identical element will stay in the window longer, the older duplicate is redundant and should be evicted.
- **Correct Invariant:** Evict if less than OR equal: `while q and nums[q[-1]] <= nums[i]: q.pop()`.

### 3. Premature Result Appending
- **Trap:** Appending `nums[deque[0]]` to the output array starting at $i = 0$.
- **Root Cause:** The first complete window of size $k$ does not finish until index $k - 1$. Appending early creates an output array of length $N$ instead of $N - k + 1$.
- **Correct Invariant:** Guard the append with `if i >= k - 1: result.append(nums[deque[0]])`.

### 4. The "Triple-Append" Duplicate Index Glitch
- **Trap:** Calling `deque.append(inx)` in multiple places (inside front eviction, after rear eviction, and at loop tail).
- **Root Cause:** When an index is appended more than once per loop iteration, duplicate twin indices (`[1, 1, 2, 2]`) contaminate the deque. When `popleft()` evicts the first copy, the second duplicate remains at the front and falsely reports stale, outdated maximums on strictly decreasing sequences.
- **Correct Invariant:** An incoming index must be appended to the deque **exactly once** per iteration, and only after both front and rear evictions are completed.

### 5. Front Eviction Contamination
- **Trap:** Appending the current index `inx` inside the `if deque[0] < inx - k + 1:` block.
- **Root Cause:** Front eviction exists solely to discard expired indices that aged out of the active window $[i - k + 1, i]$. Adding an enqueue operation here couples eviction with insertion and injects duplicate candidates.
- **Correct Invariant:** Front eviction should only execute `popleft()`; insertion belongs exclusively to the single enqueue step.

