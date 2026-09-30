# 🧮 Monotonic Stack vs Monotonic Queue — SDE Deciding Factor Master Guide

> **Primary Objective:** Within 30 seconds of reading any sequence extrema or nearest-boundary prompt, identify whether to use a Monotonic Stack or a Monotonic Deque, state the mathematical reason why the other is disqualified, and execute the optimal amortized $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm: Retrospective Horizon vs Rolling Window

Both data structures maintain elements in strictly monotonic (sorted) order to discard elements that are mathematically disqualified from ever becoming the optimal answer. However, their spatial and temporal scopes are completely different:

- **Monotonic Stack (The Echo Canyon / Retrospective Horizon):**
  Imagine shouting into a canyon where tall mountains echo sound backward. A Monotonic Stack looks **retrospectively into the unbounded past**. Elements sit on the stack indefinitely until an upcoming element in the stream is strong enough (taller or shorter) to resolve them.
  - *Primary Access:* **Single-Ended (LIFO Top Only)**.
  - *Eviction Trigger:* Solely based on **Value Dominance** (a new element arrives and violates the monotonic property).
- **Monotonic Queue / Deque (The Rolling Security Sentry):**
  Imagine a security camera peering through a moving spotlight window of fixed width $K$. Even if a gigantic candidate entered the frame 10 minutes ago, once the spotlight rolls past it, that candidate **must be evicted** because it has expired outside the valid time horizon $[i - K + 1, i]$.
  - *Primary Access:* **Double-Ended (FIFO Front Expiration + LIFO Rear Domination)**.
  - *Eviction Trigger:* Dual: **Value Dominance** at the rear AND **Time-Window Expiration** at the front.

---

## ⚙️ 2. Structural & Operational Contrast Matrix

| Dimension / Property | 🥞 Monotonic Stack (Single-Ended) | 🗄️ Monotonic Deque (Double-Ended) |
| :--- | :--- | :--- |
| **Python Primitive** | Standard `list` (`append()` and `pop()`) | `collections.deque` (`append()`, `pop()`, `popleft()`) |
| **Eviction Mechanics** | Single-point eviction from the **Top** | **Dual eviction:** Rear (dominance) + Front (expiration) |
| **Window Boundary** | **Unbounded horizon** (looks back to index 0) | **Strictly bounded window** $[i - K + 1, i]$ |
| **Stored Items** | Always **indices** (to compute width $R - L - 1$) | Always **indices** (to verify $i - \text{front} < K$) |
| **Amortized Runtime** | $\mathcal{O}(N)$ (each index pushed $\le 1$, popped $\le 1$) | $\mathcal{O}(N)$ (each index pushed $\le 1$, popped $\le 1$) |
| **Auxiliary Space** | $\mathcal{O}(N)$ worst-case | $\mathcal{O}(K)$ strictly bounded by window size |

---

## 📈 3. Cognitive Difficulty & Decision Progression

```text
Title: Monotonic Structures Cognitive Hierarchy & Deciding Flow
========================================================================================
Complexity
   ▲
   │                                                     [Monotonic Deque Window]
   │                                                    Sliding Window Extrema (LC #239)
   │                                                    Dual-Eviction: Front + Rear
   │                                                                ▲
   │                                  [Monotonic Stack Span]        │
   │                              Histogram & Rain Water (LC #84, #42)
   │                              Bottleneck Area & Bounded Heights
   │                                          ▲                     │
   │       [Monotonic Stack NGE]              │                     │
   │      Next Greater Element (LC #739, #503)│                     │
   │      Immediate Backward Resolution       │                     │
   │                 ▲                        │                     │
   └─────────────────┴────────────────────────┴─────────────────────┴────────────────────►
                   Phase 1                  Phase 2               Phase 3
                (NGE Retrospect)       (Boundary Spans)       (Sliding Window)
                  Gentle Slope             Moderate                Boss
========================================================================================
```

---

## 🧭 4. 30-Second Deciding Factor Decision Tree

When reading any interview prompt involving sequences and extrema, evaluate this tree from top to bottom:

```text
Title: 30-Second Monotonic Stack vs Monotonic Queue Routing Tree
========================================================================================
[ Problem Asks for Extrema, Nearest Boundaries, Spans, or Moving Windows ]
│
├── 1. Does the problem specify a MOVING SLIDING WINDOW of length K or time horizon [t - W, t]?
│   ├── ➔ YES: [MUST USE MONOTONIC DEQUE]
│   │   ├── Why Stack FAILS: Stack cannot evict expired elements from the bottom in O(1).
│   │   ├── Front Action: while dq[0] <= i - k: dq.popleft() (Window Expiration)
│   │   ├── Rear Action:  while nums[dq[-1]] <= num: dq.pop() (Domination Pruning)
│   │   └── Anchor: LC #239 (Sliding Window Maximum)
│   │
│   └── ➔ NO: Does the query depend on an UNBOUNDED search for NEAREST GREATER / SMALLER?
│       ├── ➔ YES: [MUST USE MONOTONIC STACK]
│       │   ├── Why Deque is REDUNDANT: No front expiration exists; elements stay until resolved.
│       │   ├── Need Nearest Greater Element? ➔ Monotonic Decreasing Stack (LC #739, #503, #496)
│       │   └── Need Bounding Bottleneck / Area? ➔ Monotonic Increasing Stack (LC #84, #42)
│       │
│       └── ➔ NO: Requires FIFO streaming without dominance pruning?
│           └── ➔ Standard FIFO Queue (LC #933)
========================================================================================
```

---

## ⚡ 5. The "Why Not the Other?" Disqualification Matrix

This is the definitive matrix explaining why each problem family mathematically rejects the alternative structure:

| Problem Family | Winning Structure | Disqualified Alternative | Why Alternative Fails Mathematically |
| :--- | :--- | :--- | :--- |
| **Sliding Window Max**<br>(LC #239) | **Monotonic Deque** | Monotonic Stack | **The Frozen Bottom Trap:** The oldest window element is trapped at the very bottom of the stack (`stack[0]`). Accessing or evicting it requires popping all newer elements above it in $\mathcal{O}(N)$ time, degrading overall runtime to $\mathcal{O}(N \cdot K) = \mathcal{O}(N^2)$ TLE! |
| **Next Greater Element**<br>(LC #739, #503) | **Monotonic Stack** | FIFO Queue | **Inversion of Recency:** A newcomer $X$ resolves the *most recently seen* smaller elements first (e.g. $[75, 71, 69]$ with incoming $72$ resolves $69$, then $71$, but stops at $75$). A FIFO queue can only evict $75$ first, exposing the wrong comparison boundary and corrupting nearest-neighbor distance! |
| **Histogram Area**<br>(LC #84) | **Monotonic Stack** | Monotonic Deque | **Unbounded Left Boundary:** When bar $H$ is popped, its left boundary is determined by whatever remains on the top of the stack. Because histograms have no fixed window $K$, a deque's front expiration mechanism is completely unused, adding useless overhead. |
| **Trapping Rain Water**<br>(LC #42) | **Monotonic Stack** | Monotonic Deque | **Horizontal Layer Peeling:** Water is trapped between the current right wall and the most recent left wall. The stack pops the trough $H_{mid}$ and measures depth against `stack[-1]` (immediate left wall) in LIFO order. A queue cannot access the immediate left neighbor without emptying. |

---

## 📐 6. Formula & Invariant Bank (Increasing vs Decreasing)

### 1. Monotonic Decreasing Stack (Next Greater Element — LC #739, LC #503)
- **The "Way":** Stack stores indices of elements waiting for a warmer/greater arrival. Incoming larger element pops smaller elements because it represents their immediate next greater neighbor.
- **Invariant:** `stack` values are strictly decreasing from bottom to top: `nums[stack[0]] > nums[stack[1]] > ... > nums[stack[-1]]`.
- **Pop Condition:**
  $$\text{while stack and nums}[i] > \text{nums}[\text{stack}[-1]]: \quad \text{prev} = \text{stack.pop}()$$
  $$\text{result}[\text{prev}] = i - \text{prev} \quad (\text{or } \text{nums}[i])$$

### 2. Monotonic Increasing Stack (Histogram Bottleneck Area — LC #84)
- **The "Way":** Stack stores indices of bars waiting for their right limiting boundary (a strictly shorter bar). When a shorter bar arrives, it acts as the right boundary ($R = i$), popping taller bars to calculate maximum rectangular area.
- **Invariant:** `stack` values are strictly increasing from bottom to top.
- **Area Calculation on Pop:**
  $$\text{height} = \text{heights}[\text{stack.pop}()]$$
  $$\text{width} = i - \text{stack}[-1] - 1 \quad (\text{or } i \text{ if stack is empty})$$
  $$\text{area} = \text{height} \times \text{width}$$

### 3. Monotonic Decreasing Deque (Sliding Window Maximum — LC #239)
- **The "Way":** Front of the deque `dq[0]` always stores the maximum element of the active window. Tail of the deque evicts elements smaller than the incoming candidate because they are both older and weaker. Front evicts elements older than the window start $i - K + 1$.
- **Invariant:** `dq` indices satisfy $i - K < \text{dq}[0] < \text{dq}[1] < \dots < \text{dq}[-1] = i$, and values strictly decrease: $\text{nums}[\text{dq}[0]] > \text{nums}[\text{dq}[1]] > \dots > \text{nums}[\text{dq}[-1]]$.
- **Dual Eviction Formulas:**
  $$\text{Front (Expiration):} \quad \text{if dq and dq}[0] \le i - K: \quad \text{dq.popleft}()$$
  $$\text{Rear (Domination):} \quad \text{while dq and nums}[\text{dq}[-1]] \le \text{nums}[i]: \quad \text{dq.pop}()$$
  $$\text{Window Maximum:} \quad \text{nums}[\text{dq}[0]] \quad (\text{recorded for } i \ge K - 1)$$

---

## 🐍 7. Canonical Code Skeletons

### Skeleton 1: Monotonic Stack (Next Greater Element)
```python
def monotonic_stack_nge(nums: list[int]) -> list[int]:
    n = len(nums)
    result = [-1] * n
    stack: list[int] = []  # Decreasing index stack

    for i in range(n):
        # Incoming larger element resolves waiting smaller elements
        while stack and nums[i] > nums[stack[-1]]:
            prev_idx = stack.pop()
            result[prev_idx] = nums[i]  # or distance: i - prev_idx
        stack.append(i)

    return result
```

### Skeleton 2: Monotonic Deque (Sliding Window Maximum)
```python
from collections import deque

def monotonic_deque_sliding_window(nums: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()  # Decreasing index deque
    result: list[int] = []

    for i, num in enumerate(nums):
        # 1. Front Eviction: Purge expired window indices
        if dq and dq[0] <= i - k:
            dq.popleft()

        # 2. Rear Eviction: Purge dominated weaker candidates
        while dq and nums[dq[-1]] <= num:
            dq.pop()

        # 3. Append current index
        dq.append(i)

        # 4. Record maximum once window reaches full capacity
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
```

---

## 🔬 8. Python Memory Realities

```text
Title: Memory Access & Allocation: Stack (list) vs Deque (collections.deque)
========================================================================================
1. Python list as Stack:
   - Elements stored in single contiguous memory block of PyObject* pointers.
   - append() and pop(): O(1) amortized.
   - Superb CPU cache spatial locality when scanning recent stack top elements.
   - CANNOT do popleft() or bottom eviction: pop(0) takes O(N) via memmove().

2. collections.deque as Queue / Deque:
   - Implemented as doubly-linked block list in C (each block holds 64 pointers).
   - append(), pop(), appendleft(), popleft(): Strict O(1).
   - Advancing front merely moves an internal pointer inside the head block.
   - Disadvantage: dq[i] random indexing is O(N) (must traverse linked blocks).
   - Rule: NEVER index into the middle of a deque; only access dq[0] and dq[-1]!
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Storing Values Instead of Indices
- **Mistake:** Pushing raw values (`stack.append(num)`) instead of array indices.
- **Why It Fails:** Both Monotonic Stack (for distance/width $R - L - 1$) and Monotonic Deque (for window validity $i - \text{dq}[0] < K$) require index coordinates. Raw values lose all spatial context.
- **10-Second Recall Fix:** Follow the Golden Rule: Always push indices `stack.append(i)` / `dq.append(i)`. Access values via `nums[stack[-1]]`.

### 2. The Frozen Bottom Trap (Attempting Stack for Sliding Windows)
- **Mistake:** Attempting to solve LC #239 using a single monotonic stack.
- **Why It Fails:** As the window slides forward, the element that falls outside the window is at the bottom of the stack (`stack[0]`). A stack cannot pop from the bottom without dumping all elements above it, triggering an $\mathcal{O}(N)$ operation per window slide.
- **10-Second Recall Fix:** The moment a problem has a sliding boundary $K$, immediately disqualify Stack; use `collections.deque`.

### 3. Redundant Buildup Loop in Monotonic Deques
- **Mistake:** Writing two separate loops for Monotonic Deque: one loop for the first $K-1$ elements, and a second loop for the remaining array.
- **Why It Fails:** Duplicates identical rear-pruning code across two places, creating off-by-one errors and the notorious "Triple-Append" bug.
- **10-Second Recall Fix:** Use a single loop from `i = 0` to `N - 1`; record results conditionally: `if i >= k - 1: result.append(nums[dq[0]])`.

### 4. Forgetting Sentinel Flush in Histogram Area
- **Mistake:** Running monotonic stack on `heights` without appending a trailing zero.
- **Why It Fails:** Non-decreasing bars remaining on the stack when the loop ends represent open rectangles whose areas are never evaluated.
- **10-Second Recall Fix:** Append a `0`-height sentinel to `heights` before running the loop: `heights.append(0)`.

---

## 📚 10. Comprehensive Problem Library

| Problem | LeetCode ID | Workspace Code File | Winning Structure | Deciding Factor Summary |
| :--- | :--- | :--- | :--- | :--- |
| **Daily Temperatures** | LC #739 | [`10_lc739_daily_temperatures.py`](../code/stacks/stack_monotonic/10_lc739_daily_temperatures.py) | **Monotonic Stack** (Decreasing) | Unbounded lookback; newest warmer day resolves nearest colder day in LIFO order. |
| **Next Greater Element II** | LC #503 | [`11_lc503_next_greater_element_ii.py`](../code/stacks/stack_monotonic/11_lc503_next_greater_element_ii.py) | **Monotonic Stack** (Circular) | $2N$ iteration with modulo `i % N`; nearest greater neighbor lookup. |
| **Largest Rectangle** | LC #84 | [`13_lc84_largest_rectangle_in_histogram.py`](../code/stacks/stack_monotonic/13_lc84_largest_rectangle_in_histogram.py) | **Monotonic Stack** (Increasing) | Shorter bar is bottleneck; pops taller bars to calculate width $R - L - 1$. |
| **Trapping Rain Water** | LC #42 | [`14_lc42_trapping_rain_water.py`](../code/stacks/stack_monotonic/14_lc42_trapping_rain_water.py) | **Monotonic Stack** (Layered) | Horizontal layer trapping between current right wall and immediate left wall. |
| **Sliding Window Max** | LC #239 | [`18_lc239_sliding_window_maximum.py`](../code/queues/queue_monotonic_deque/18_lc239_sliding_window_maximum.py) | **Monotonic Deque** (Dual Evict) | Moving window $[i - K + 1, i]$ requires front expiration $\mathcal{O}(1)$ alongside rear dominance. |

---

## 📎 11. Variation Notes Directory

- 📘 **[Daily Temperatures (NGE Archetype)](stacks/monotonic_stack/01_daily_temperatures.md):** Deep breakdown of monotonic decreasing stack and day-distance math.
- 📗 **[Largest Rectangle in Histogram](stacks/monotonic_stack/04_largest_rectangle_in_histogram.md):** Bottleneck height resolution, left/right bounding width derivations, and zero-sentinel flush.
- 📕 **[Trapping Rain Water](stacks/monotonic_stack/05_trapping_rain_water.md):** Horizontal layer peeling vs two-pointer vertical column math.
- 📙 **[Sliding Window Maximum](queues/monotonic_deque/01_sliding_window_maximum.md):** Monotonic decreasing deque, dual eviction mechanics, and CPython block list realities.
