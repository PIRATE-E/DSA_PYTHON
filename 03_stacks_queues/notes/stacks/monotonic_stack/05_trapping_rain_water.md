# 🥞 Trapping Rain Water (LeetCode #42) — Archetype 3C: Monotonic Decreasing Stack

> **Problem Focus:** Given `n` non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.  
> **Difficulty:** Hard | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Trapping Rain Water - Leetcode 42 - Python](https://www.youtube.com/watch?v=ZI2z5TQ0MQE) — Visual explanation of horizontal slices vs two-pointer vertical columns.
- 🎥 **Striver (take U forward):** [Trapping Rainwater | Stack & Optimal Approaches](https://www.youtube.com/watch?v=m18Hntz4go8) — Mathematical derivation of boundary walls and trough depths.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Hydrological Catchment & Flood Basin Modeling (GIS):** In civil and environmental engineering, flood simulation engines process Digital Elevation Models (DEM) from LIDAR scans to predict reservoir storage volumes and watershed runoff. Calculating how much water pools between topographical ridges is solved in $O(N)$ linear time by modeling elevation dips as bounded troughs.
- **Physical Metaphor (The Stepped Quarry / Ice Cube Tray):** Water cannot pool in mid-air or on a downward slope. If terrain keeps sloping downward ($4 \to 2 \to 1$), water instantly cascades off the edge. Water can ONLY pool when an upward ridge appears on the right! That upward ridge acts as the **Right Wall**. The dip at the bottom is the **Trough Floor**, and the previous higher ground is the **Left Wall**. You fill the basin with water **horizontally, layer by layer**, from the deepest floor upwards.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Two Mental Models for Trapping Rain Water
There are two ways to calculate trapped water:
1. **Vertical Column-by-Column (Two Pointers / Prefix Max):** For each bar $i$, calculate how much water sits directly on top of it: $\min(\text{max\_left}, \text{max\_right}) - \text{height}[i]$.
2. **Horizontal Layer-by-Layer (Monotonic Stack):** Whenever a right boundary wall appears, calculate horizontal rectangular slices of trapped water bounded between a left wall and a right wall.

### 2. Why a Monotonic Decreasing Stack?
As long as bar heights are descending or equal (e.g., $[4, 2, 1, 0]$), each bar is lower than the previous bar. No water can be trapped yet because there is no right boundary wall to hold it!
We store indices of bars in a **Monotonic Decreasing Stack**.

### 3. The Trough Triad: Bottom, Left Wall, Right Wall
The exact moment an incoming bar is **taller** than the stack top (`curr_h > heights[stack[-1]]`):
A trough has been detected!
1. **The Trough Bottom ($B$):** The top element is popped: `bottom_idx = stack.pop()`.
2. **The Left Wall ($L$):** If the stack is now empty, there is no left wall to hold water (it spills to the left) $\implies$ break! If the stack has elements, the new top is the left wall: `left_idx = stack[-1]`.
3. **The Right Wall ($R$):** The incoming taller bar is the right wall: `right_idx = i`.

### 4. The Horizontal Slice Equations
$$\text{Bounded Water Level} = \min(\text{heights}[L], \text{heights}[R])$$
$$\text{Water Depth} = \text{Bounded Water Level} - \text{heights}[B]$$
$$\text{Trough Width} = R - L - 1$$
$$\text{Trapped Water Slice} = \text{Water Depth} \times \text{Trough Width}$$

We repeat this eviction loop as long as the incoming bar continues to be taller than the elements on the stack, filling the trough layer by layer upwards!

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]`

```text
Elevation & Trapped Water (Layer-by-Layer):
  3 |                               ┌──┐
  2 |                ┌──┐~~~~~~~~~~~│██│  ┌──┐
  1 |       ┌──┐~~~~~│██│  ┌──┐~~~~~│██│  │██│
  0 └──┴────┴──┴─────┴──┴──┴──┴─────┴──┴──┴──┴──
Index: 0    1   2     3   4   5  6  7  8  9 10 11
Heights:[0, 1,  0,    2,  1,  0, 1, 3, 2, 1, 2, 1]
```

### Trace of Troughs as They Pop:

| Step & Right Wall ($R$) | Popped Floor ($B$) | Left Wall ($L$) | Depth = $\min(h[L], h[R]) - h[B]$ | Width = $R - L - 1$ | Water Trapped |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `i=3 (h=2)` | `idx=2 (h=0)` | `idx=1 (h=1)` | $\min(1, 2) - 0 = \mathbf{1}$ | $3 - 1 - 1 = \mathbf{1}$ | $1 \times 1 = \mathbf{1}$ |
| `i=6 (h=1)` | `idx=5 (h=0)` | `idx=4 (h=1)` | $\min(1, 1) - 0 = \mathbf{1}$ | $6 - 4 - 1 = \mathbf{1}$ | $1 \times 1 = \mathbf{1}$ |
| `i=7 (h=3)` | `idx=6 (h=1)` | `idx=4 (h=1)` | $\min(1, 3) - 1 = 0$ | $7 - 4 - 1 = 2$ | $0 \times 2 = \mathbf{0}$ |
| `i=7 (h=3)` | `idx=4 (h=1)` | `idx=3 (h=2)` | $\min(2, 3) - 1 = \mathbf{1}$ | $7 - 3 - 1 = \mathbf{3}$ | $1 \times 3 = \mathbf{3}$ |
| `i=10 (h=2)`| `idx=9 (h=1)` | `idx=8 (h=2)` | $\min(2, 2) - 1 = \mathbf{1}$ | $10 - 8 - 1 = \mathbf{1}$| $1 \times 1 = \mathbf{1}$ |

**Total Trapped Rain Water:** $1 + 1 + 0 + 3 + 1 = \mathbf{6}$ units!

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ amortized. Each bar index is pushed onto the stack exactly once and popped at most once.
- **Space Complexity:** $O(N)$ auxiliary space for the stack in the worst-case (strictly descending elevations).

---

## ⚠️ The Learner Pitfall Archive

### 1. Forgetting the "Empty Stack After Pop" Check
- **Trap:** Assuming a Left Wall always exists after popping the bottom.
- **Root Cause:** If you pop the bottom and the stack is now empty, there is no left ridge to hold the water. Water spills out to the left!
- **Correct Invariant:** `if not stack: break`.

### 2. Confusing Horizontal Slices with Vertical Columns
- **Trap:** Trying to compute water as `min(left_wall, right_wall) - curr_height`.
- **Root Cause:** In the stack approach, we fill water horizontally. The depth is the difference between the bounded water level and the *popped bottom* floor!
- **Correct Invariant:** $\text{Depth} = \min(h[L], h[R]) - h[B]$.

### 3. The Equal-Height Eviction Trap (`>` vs `>=`)
- **Trap:** Using `>=` in the `while` loop condition (`curr_h >= height[stack[-1]]`).
- **Root Cause:** Adjacent bars with identical elevation cannot trap water between themselves. Popping equal bars immediately forces zero-depth calculations ($\min(h, h) - h = 0$).
- **Correct Invariant:** Use strict inequality `curr_h > height[stack[-1]]`. Equal-height bars rest comfortably on the stack and get bounded together when a genuinely taller retaining wall appears.
