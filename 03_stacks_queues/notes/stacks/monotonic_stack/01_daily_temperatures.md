# 🥞 Daily Temperatures (LeetCode #739) — Archetype 3A: Monotonic Stack

> **Problem Focus:** Given an array of integers `temperatures`, find the number of days you must wait after the $i$-th day to get a warmer temperature. Return `0` if no future day is warmer.  
> **Difficulty:** Medium | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Daily Temperatures - Monotonic Stack - Leetcode 739 - Python](https://www.youtube.com/watch?v=cTBiBSnjO3c) — Visual walk-through of the monotonic decreasing index stack and why it achieves $O(N)$ linear time.
- 🎥 **Striver (take U forward):** [Next Greater Element Series](https://takeuforward.org/) — Deep-dive derivation of the monotonic stack pattern for nearest greater element problems.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Financial Volatility & Stock Breakout Signals:** In algorithmic trading, systems monitor asset prices to detect breakout events (the first day price exceeds the previous local high). A naive search scans forward on every tick, which grinds trading engines to a halt during high volume. A monotonic stack maintains an active watchlist in strict sorted order, resolving waiting sell orders in real-time as prices surge.
- **Physical Metaphor (The Movie Theater Line):** Imagine people of varying heights waiting in a single-file line. If a shorter person joins behind a taller person, the taller person can still see over them. But when a much taller person steps in, they completely block the view of every shorter person in front of them! That tall person is the exact "next taller neighbor" those shorter people were waiting to encounter. Once seen, the shorter people leave the line, satisfied.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Waste in Brute Force ($O(N^2)$)
A naive solution uses nested loops: for day $i$, scan all future days $j > i$ until finding `temperatures[j] > temperatures[i]`.
$$\text{Worst Case (Descending array: } [100, 99, 98, \dots, 1]): \sum_{i=1}^{N} (N - i) = \frac{N(N - 1)}{2} = O(N^2)$$
For $N = 10^5$, $N^2 = 10^{10}$ operations, which causes a **Time Limit Exceeded (TLE)** error. The waste occurs because we repeatedly scan past the same colder days over and over again!

### 2. What Does "Monotonic" Mean?
A data structure is **monotonic** if its contents preserve a consistent sorted order throughout all mutations:
- **Monotonic Increasing Stack:** Elements strictly increase from bottom to top: $[10, 20, 30]$.
- **Monotonic Decreasing Stack:** Elements strictly decrease from bottom to top: $[75, 71, 69]$.

### 3. Why We MUST Store Indices (Not Just Values)
If you only push temperatures like `73` onto the stack, you know a colder day is waiting, but you have no idea **which day** it was!
By storing the **day index** ($i$):
- You get the temperature value instantly: `temperatures[i]`
- You compute the day gap instantly: $\text{wait\_days} = \text{curr\_day} - i$

### 4. The Eviction & Resolution Invariant
We maintain a **Monotonic Decreasing Stack** of day indices:
1. Initialize the answer array with zeros: `res = [0] * len(temperatures)`.
2. For each day `curr_day, curr_temp in enumerate(temperatures)`:
   - While the stack is non-empty and `curr_temp > temperatures[stack[-1]]`:
     - The top day on the stack has found its next warmer day!
     - Pop `prev_day = stack.pop()`
     - Record the distance: `res[prev_day] = curr_day - prev_day`
   - Push `curr_day` onto the stack.
3. Days that remain on the stack at the end never encountered a warmer day, staying `0`.

### 5. Why the Nested While-Loop Runs in $O(N)$ Time
Although there is a `while` loop inside a `for` loop:
- Every day index is pushed onto the stack **exactly once**.
- Every day index is popped from the stack **at most once**.
- Total stack operations $\le 2N$.
- Amortized complexity is strictly $O(N)$ linear time!

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `[73, 74, 75, 71, 69, 72, 76, 73]`

```text
Day | Temp | Stack Before Eviction | Eviction / Pop Action              | res Array State
-----------------------------------------------------------------------------------------------------
 0  | 73°  | [ ]                   | None (Push 0)                      | [0, 0, 0, 0, 0, 0, 0, 0]
 1  | 74°  | [ 0(73°) ]            | 74° > 73° ➔ Pop 0: res[0] = 1-0=1  | [1, 0, 0, 0, 0, 0, 0, 0]
    |      |                       | Push 1                             |
 2  | 75°  | [ 1(74°) ]            | 75° > 74° ➔ Pop 1: res[1] = 2-1=1  | [1, 1, 0, 0, 0, 0, 0, 0]
    |      |                       | Push 2                             |
 3  | 71°  | [ 2(75°) ]            | 71° < 75° ➔ None (Push 3)          | [1, 1, 0, 0, 0, 0, 0, 0]
 4  | 69°  | [ 2(75°), 3(71°) ]    | 69° < 71° ➔ None (Push 4)          | [1, 1, 0, 0, 0, 0, 0, 0]
 5  | 72°  | [ 2(75°), 3, 4(69°) ] | 72° > 69° ➔ Pop 4: res[4] = 5-4=1  | [1, 1, 0, 0, 1, 0, 0, 0]
    |      |                       | 72° > 71° ➔ Pop 3: res[3] = 5-3=2  | [1, 1, 0, 2, 1, 0, 0, 0]
    |      |                       | 72° < 75° ➔ Stop! Push 5           |
 6  | 76°  | [ 2(75°), 5(72°) ]    | 76° > 72° ➔ Pop 5: res[5] = 6-5=1  | [1, 1, 0, 2, 1, 1, 0, 0]
    |      |                       | 76° > 75° ➔ Pop 2: res[2] = 6-2=4  | [1, 1, 4, 2, 1, 1, 0, 0]
    |      |                       | Push 6                             |
 7  | 73°  | [ 6(76°) ]            | 73° < 76° ➔ None (Push 7)          | [1, 1, 4, 2, 1, 1, 0, 0]
-----------------------------------------------------------------------------------------------------
End of scan: Days 6 and 7 were never evicted ➔ Remain 0!
Final Result: [1, 1, 4, 2, 1, 1, 0, 0]
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ single pass over the array of $N$ days.
- **Space Complexity:** $O(N)$ auxiliary stack space. In the worst case (strictly descending temperatures), all $N$ indices wait on the stack simultaneously.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Value vs Index Stack Trap
- **Trap:** Storing `temperatures[i]` directly on the stack instead of index `i`.
- **Consequence:** You know a warmer temperature arrived, but you cannot compute how many days elapsed without an expensive lookup.
- **Rule:** Always push index `i`. Query temperature via `temperatures[stack[-1]]`.

### 2. Strict Inequality (`>`) vs Non-Strict (`>=`)
- **Trap:** Writing `while curr_temp >= temperatures[stack[-1]]:`.
- **Consequence:** Equal temperatures (e.g. `[70, 70]`) evict each other. But the problem specifies a *strictly warmer* day.
- **Rule:** Use strictly greater `>`: `curr_temp > temperatures[stack[-1]]`.

### 3. The Unresolved Tail Elements
- **Trap:** Attempting to assign `0` at the end by iterating over leftover stack elements.
- **Rule:** Initialize the entire output list with zeros upfront (`res = [0] * len(temperatures)`). Any day never popped naturally retains `0`.

### 4. The "Over-Popping" Trap (Core Mental Model Inversion)
- **Trap:** Assuming that if `curr_temp > temperatures[stack[-1]]`, then `curr_temp` is greater than *all* elements in the stack, and popping elements unconditionally with `while stack:`.
- **Mathematical Reality:** In a monotonic decreasing stack, the *smallest* value is at the top (`stack[-1]`), and values become *larger* deeper down the stack (`stack[0]`). If `curr_temp` exceeds the top, it only beats the top; it does **not** mean it beats the deeper, larger temperatures!
- **Rule:** Always guard the pop condition with a live value comparison: `while stack and curr_temp > temperatures[stack[-1]]:`.

### 5. The "Duplicate Push" Trap (Pre-Check `if` vs Unconditional Invariant Push)
- **Trap:** Checking `if not stack or curr_temp < temperatures[stack[-1]]: stack.append(curr_inx)` before the while loop, and then having an unconditional `stack.append(curr_inx)` after the while loop.
- **Consequence:** Cold days are appended in the `if` block, skip the `while` loop, and then are appended *again* at the bottom. This duplicates indices in the stack ($2N$ memory), causes double pops, and can trigger Time Limit Exceeded (TLE) on large inputs.
- **Rule:** Monotonic stack insertion never needs a pre-check `if`. If the newcomer is colder, the `while` loop condition (`curr_temp > top`) naturally evaluates to `False` and runs 0 times. The single `stack.append(curr_inx)` at the loop bottom cleanly handles both colder and warmer days.

### 6. The Result Appending Order Trap
- **Trap:** Using `result.append(curr_inx - smaller_inx)` as colder days are evicted.
- **Consequence:** Days are resolved out of chronological order (a day far in the past might be resolved today, while yesterday was resolved earlier). Appending to a dynamic list scrambles the output indices.
- **Rule:** Pre-allocate the answer array upfront (`result = [0] * len(temperatures)`) and assign values directly by their original index: `result[smaller_inx] = curr_inx - smaller_inx`.
