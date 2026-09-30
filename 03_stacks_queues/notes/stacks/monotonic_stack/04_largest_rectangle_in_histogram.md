# 🥞 Largest Rectangle in Histogram (LeetCode #84) — Archetype 3B: Monotonic Increasing Stack

> **Problem Focus:** Given an array of integers `heights` representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.  
> **Difficulty:** Hard | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Largest Rectangle in Histogram - Monotonic Stack - Leetcode 84 - Python](https://www.youtube.com/watch?v=zx5SwR138WI) — Visual walk-through of the monotonic increasing stack, index boundaries, and why it runs in $O(N)$ linear time.
- 🎥 **Striver (take U forward):** [Largest Rectangle in Histogram | 2 Optimal Approaches](https://www.youtube.com/watch?v=X0X6G-eWgQ8) — Detailed derivation of Previous Smaller Element (PSE) and Next Smaller Element (NSE).

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Silicon Wafer Layout & Photolithography:** In semiconductor fabrication, automated optical inspection tools must find the largest defect-free rectangular bounding box on a silicon wafer to maximize the placement of monolithic integrated circuits. A naive $O(N^2)$ algorithm stalls wafer inspection pipelines, whereas a monotonic stack solves maximal rectilinear sub-regions in $O(N)$ linear time.
- **Physical Metaphor (The Expanding Horizontal Banner):** Imagine every bar in the histogram as a vertical pillar. For each pillar of height $H$, you want to stretch a wide horizontal banner of exact height $H$ as far to the left and right as possible. The banner glides effortlessly over any pillar that is taller than or equal to $H$. But the moment it encounters a pillar strictly **shorter** than $H$ on either side, it smacks into a wall! That shorter pillar on the left is your **Left Boundary ($L$)**, and the shorter pillar on the right is your **Right Boundary ($R$)**. The maximum width your banner can span is $W = R - L - 1$.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Brute Force Search ($O(N^2)$)
A naive approach considers every single bar $i$ as the "bottleneck" height $H = \text{heights}[i]$:
- Scan left until finding a bar shorter than $H$.
- Scan right until finding a bar shorter than $H$.
- For an array of size $N = 10^5$, checking both directions for every bar takes $O(N^2) = 10^{10}$ operations, causing an immediate **Time Limit Exceeded (TLE)**.

### 2. The Core Geometric Invariant
To maximize area, every rectangle is bounded by some bar that acts as the limiting minimum height:
$$\text{Area}(i) = \text{heights}[i] \times (R - L - 1)$$
Where:
- $L = \text{Index of the First Smaller Bar to the Left}$
- $R = \text{Index of the First Smaller Bar to the Right}$
- The span of bars included is strictly between $L$ and $R$: indices $L+1, L+2, \dots, R-1$.
- Total width is: $(R - 1) - (L + 1) + 1 = R - L - 1$.

### 3. The Paradigm Shift: Monotonic Increasing Stack
In previous problems (LC 739, 503, 496), we used a **Monotonic Decreasing Stack** to find the *Next Greater Element*.  
Here, we want the **Next Smaller Element** on both sides $\implies$ we maintain a **Monotonic Increasing Stack**!

When storing indices of bars in strictly increasing height order:
1. While the current bar is shorter than the bar at `stack[-1]`:
   - The current index $i$ is the **Right Boundary ($R$)** for the taller bar on the stack!
   - We pop the top bar: `h = heights[stack.pop()]`.
   - What is the **Left Boundary ($L$)** for this popped bar? It is the **new top of the stack**! Because the stack is strictly increasing, the element directly below it is guaranteed to be the nearest bar to its left that is strictly shorter than $h$!
   - If the stack is now empty, there is no smaller bar to the left $\implies L = -1$ (it extends all the way to index 0).
   - $\text{Width} = R - L - 1 = i - L - 1$.
   - $\text{Area} = h \times \text{Width}$.

### 4. The Sentinel Protocol (`heights + [0]`)
What happens to bars that remain on the stack after the loop ends? They never encountered a smaller bar to the right, meaning their right boundary is the virtual end of the array ($R = N$).  
Instead of writing duplicate cleanup logic after the main loop, append a **virtual sentinel bar of height 0** at index $N$:
- Since all bar heights are $\ge 0$, a final bar of height `0` is strictly smaller than every valid bar.
- It automatically forces the `while` loop to pop and calculate the area for **every single bar remaining on the stack**!

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `heights = [2, 1, 5, 6, 2, 3]` with Sentinel `0` appended $\implies$ `[2, 1, 5, 6, 2, 3, 0]`

```text
Index:   0    1    2    3    4    5    6 (Sentinel)
Height: [2,   1,   5,   6,   2,   3,   0]

Step 0: i=0, h=2
  Stack empty -> Push 0. Stack: [0 (h=2)]

Step 1: i=1, h=1
  1 < heights[0]=2 -> Evict 0!
  Popped idx=0 (h=2). R = 1.
  Stack now empty -> L = -1.
  Width = R - L - 1 = 1 - (-1) - 1 = 1.
  Area = 2 * 1 = 2. max_area = 2.
  Push 1. Stack: [1 (h=1)]

Step 2: i=2, h=5
  5 > heights[1]=1 -> Push 2. Stack: [1 (h=1), 2 (h=5)]

Step 3: i=3, h=6
  6 > heights[2]=5 -> Push 3. Stack: [1 (h=1), 2 (h=5), 3 (h=6)]

Step 4: i=4, h=2
  2 < heights[3]=6 -> Evict 3!
  Popped idx=3 (h=6). R = 4.
  Stack top is 2 -> L = 2.
  Width = 4 - 2 - 1 = 1.
  Area = 6 * 1 = 6. max_area = 6.

  2 < heights[2]=5 -> Evict 2!
  Popped idx=2 (h=5). R = 4.
  Stack top is 1 -> L = 1.
  Width = 4 - 1 - 1 = 2.
  Area = 5 * 2 = 10. max_area = 10! ⭐ MAXIMUM RECTANGLE FOUND

  2 > heights[1]=1 -> Stop evictions. Push 4.
  Stack: [1 (h=1), 4 (h=2)]

Step 5: i=5, h=3
  3 > heights[4]=2 -> Push 5. Stack: [1 (h=1), 4 (h=2), 5 (h=3)]

Step 6: i=6, h=0 (Sentinel flushes remaining stack!)
  0 < heights[5]=3 -> Evict 5!
  Popped idx=5 (h=3). R = 6, L = 4. Width = 6 - 4 - 1 = 1. Area = 3 * 1 = 3.

  0 < heights[4]=2 -> Evict 4!
  Popped idx=4 (h=2). R = 6, L = 1. Width = 6 - 1 - 1 = 4. Area = 2 * 4 = 8.

  0 < heights[1]=1 -> Evict 1!
  Popped idx=1 (h=1). R = 6, L = -1. Width = 6 - (-1) - 1 = 6. Area = 1 * 6 = 6.

Final Result: 10
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ amortized. Each index is pushed onto the stack exactly once and popped at most once. All area calculations occur in $O(1)$ upon pop.
- **Space Complexity:** $O(N)$ auxiliary space for the stack to hold bar indices in the worst case (strictly increasing heights).

---

## ⚠️ The Learner Pitfall Archive

### 1. The Width Calculation Off-By-One Trap
- **Trap:** Calculating width as $R - L$ or $R - \text{popped\_idx}$.
- **Root Cause:** Both $L$ and $R$ are exclusive boundaries (they are the indices of bars that are *shorter* than $h$ and cannot be part of the rectangle).
- **Correct Invariant:** $\text{Width} = R - L - 1$.

### 2. The Empty Stack Left-Boundary Trap
- **Trap:** Assuming `stack[-1]` always exists when computing $L$.
- **Root Cause:** If a bar is popped and the stack becomes empty, that bar was shorter than or equal to everything before it.
- **Correct Invariant:** If `not stack`, $L = -1$, yielding $\text{Width} = R - (-1) - 1 = R$.

### 3. Missing Unprocessed Bars at Array End
- **Trap:** Scanning only through `range(len(heights))` and forgetting that elements remaining on the stack still form valid rectangles extending to index $N$.
- **Correct Invariant:** Append a virtual height `0` at index $N$ (or run a cleanup loop with $R = N$).

### 4. The `tall_bar_inx - 1` vs `stack[-1]` Confusion Trap
- **Trap:** Assuming `left_wall` can be computed as `tall_bar_inx - 1` instead of inspecting `stack[-1]`.
- **Root Cause:** `tall_bar_inx - 1` is an immediate physical neighbor index in the array. Because the monotonic stack evicts intermediate taller elements, `stack[-1]` can point to a barrier multiple positions to the left (or empty if none exists).
- **Correct Invariant:** `left_wall = stack[-1] if stack else -1`. This provides the true nearest smaller boundary in $O(1)$ time without backward linear scanning.

### 5. The Left-Extension Blindspot in Strictly Decreasing Arrays (`[5, 4, 3, 2, 1]`)
- **Trap:** Calculating `width = right_small_inx - tall_bar_inx`, assuming a popped bar only spans rightward toward the incoming smaller element.
- **Root Cause:** A bar can extend leftward across any predecessors that are taller than it! When array is strictly decreasing, each popped bar leaves an empty stack, meaning all elements to its left were taller than it.
- **Correct Invariant:** When stack is empty upon pop, $L = -1$, yielding $\text{Width} = R - (-1) - 1 = R$. For example, at bar 3 (height 3) with $R = 3$, it spans across indices 0, 1, 2 with $\text{Width} = 3$, producing $\text{Area} = 3 \times 3 = 9$.
