# 🗄️ Queue Patterns Master Cheat Sheet — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any Queue or Deque interview prompt, identify the exact archetype, state its pointer wrapping or monotonic pruning invariant, and execute the clean $\mathcal{O}(1)$ time implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

The Queue is governed strictly by **FIFO Fairness** (First-In, First-Out), where insertions occur at the rear (tail) and evictions occur at the front (head).

- **The Single-Line Service Counter Metaphor:**
  Imagine a bank or ticket counter where customers line up. New arrivals join the back of the line; the teller serves whoever has been waiting the longest at the front. No customer can cut the line.
- **Double-Ended Queues (Deque):**
  A double-ended queue permits insertion and removal at both ends. It functions as a specialized candidate filter, allowing front eviction for expired window boundaries and rear eviction for dominated candidates.
- **Cross-Domain Architectural Contrast:**
  For full architectural contrast against Last-In, First-Out (LIFO) Stacks, see [`notes/stacks_and_queues_master_guide.md`](../stacks_and_queues_master_guide.md).

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Primitive |
| :--- | :--- | :--- | :--- | :--- |
| **Enqueue** | `push(x)` / `append(x)` | Inserts new element at the Rear (Tail) | $\mathcal{O}(1)$ constant | `deque.append(x)` |
| **Dequeue** | `pop()` / `popleft()` | Removes & returns oldest element from the Front | $\mathcal{O}(1)$ constant | `deque.popleft()` |
| **Peek Front** | `front()` / `peek()` | Inspects front element without removal | $\mathcal{O}(1)$ constant | `deque[0]` |
| **Peek Rear** | `rear()` | Inspects tail element without removal | $\mathcal{O}(1)$ constant | `deque[-1]` |
| **Empty / Full**| `is_empty()` / `is_full()`| Checks capacity boundaries | $\mathcal{O}(1)$ constant | `len(q) == 0` / `count == cap` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Queues Cognitive Difficulty Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 7]
   │                                                 Monotonic Deque Window
   │                                                       (LC #239)
   │                                                           ▲
   │                                   [Archetype 6 & 8]       │
   │                              FIFO Streams & Simulation    │
   │                                  (LC #933, LC #225)       │
   │                                           ▲               │
   │       [Archetype 5]                       │               │
   │     Circular Ring Buffer                  │               │
   │      (LC #622, LC #641)                   │               │
   │              ▲                            │               │
   └──────────────┴────────────────────────────┴───────────────┴────────────────────────►
               Phase 1                      Phase 2         Phase 3
            (Ring Buffer)                 (Streaming)     (Final Boss)
             Gentle Slope                   Moderate         Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Circular Ring Buffers (LC #622, LC #641):** Builds physical hardware intuition. Teaches modulo pointer wrapping `(tail + 1) % K`, counter-clockwise steps `(head - 1 + K) % K`, and count-based disambiguation.
2. **Phase 2: FIFO Streams & Queue Simulation (LC #933, LC #225):** Dynamic stream mechanics. Employs `collections.deque` block-lists for time-window expiration and single-queue cyclic rotation for LIFO simulation.
3. **Phase 3: Monotonic Deque Window Titan (LC #239):** Double-ended sliding window optimization. Combines front eviction for expired indices with rear eviction for dominated candidate values.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: 30-Second Queue Decision Tree
========================================================================================
[ Problem Prompt Involving Ordered Processing / Windows / Streaming Data ]
│
├── 1. Need FIXED-CAPACITY memory buffer with zero reallocation?
│   └── ➔ Archetype 5: Ring Buffer / Circular Queue
│       ├── Unidirectional buffer? ➔ LC #622 (Design Circular Queue)
│       └── Bidirectional buffer? ➔ LC #641 (Design Circular Deque)
│
├── 2. Need EXTREMUM (Min / Max) inside a moving SLIDING WINDOW?
│   └── ➔ Archetype 7: Monotonic Deque (LC #239: Sliding Window Maximum)
│       ├── Front: Always holds the maximum candidate (O(1) access)
│       └── Rear: Evicts smaller elements as new element arrives
│
├── 3. Need TIME-WINDOW EXPIRATION or STREAM RATE LIMITING?
│   └── ➔ Archetype 6: FIFO Stream Buffering (LC #933: Number of Recent Calls)
│       └── Eviction: while deque and deque[0] < current_time - window: popleft()
│
├── 4. Need SIMULATING LIFO STACK using FIFO QUEUE primitives?
│   └── ➔ Archetype 8: Queue State Simulation (LC #225: Implement Stack using Queues)
│       └── Mechanism: Append x, then rotate (curr_size - 1) older elements to rear
│
└── ⏳ DEFERRED PREVIEW: Breadth-First Search (BFS) [Topic 5/7 Preview]
    ├── Tree / Graph shortest path in unweighted edges?
    ├── Mechanism: FIFO Queue processing nodes level-by-level
    └── Anchors: LC #102 (Binary Tree Level Order), LC #200 (Number of Islands)
========================================================================================
```

---

## ⚡ 5. Master Queue Archetype Matrix

| Archetype Family | Trigger Keywords | Core Invariant & Mechanics | Anchor Problems |
| :--- | :--- | :--- | :--- |
| **5: Ring Buffer** | "Fixed capacity", "circular queue", "ring buffer", "bounded array" | Modulo pointer wrapping: `(idx + 1) % K`. Distinguish full vs empty via `count` tracker. | LC #622, LC #641 |
| **6: Stream Buffering** | "Recent calls", "sliding time window of 3000ms", "rate limiter" | FIFO timestamp queue: Append event; pop expired elements from front in $\mathcal{O}(1)$. | LC #933 |
| **7: Monotonic Deque** | "Sliding window maximum", "minimum in all subarrays of size k" | Double-ended monotonic pruning: Evict expired front, pop inferior back. | LC #239 |
| **8: Queue Simulation** | "Implement stack using queues", "simulate FIFO with LIFO" | Cyclic rotation: Append element and rotate $(N - 1)$ older elements to rear. *(LC #232 owned by Stack).* | LC #225 |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. Modulo Pointer Wrapping (Clockwise & Counter-Clockwise)
- **Clockwise Step (Enqueue / insertLast / deleteFront):**
  $$\text{tail} = (\text{tail} + 1) \pmod K$$
- **Counter-Clockwise Step (insertFront in Circular Deque):**
  $$\text{head} = (\text{head} - 1 + K) \pmod K$$
- **Relative Rear Calculation:** When tracking `head` and `count`, the rear index is derived without a separate pointer:
  $$\text{rear\_idx} = (\text{head} + \text{count} - 1) \pmod K$$

### 2. Disambiguating Full vs Empty States in Ring Buffers
- **The Problem:** In a circular buffer of size $K$, when `head == tail`, the queue is either completely EMPTY (0 items) or completely FULL ($K$ items).
- **The Way:** Maintain an explicit integer counter `count = 0`:
  $$\text{isEmpty}() \iff \text{count} == 0$$
  $$\text{isFull}() \iff \text{count} == K$$

### 3. Monotonic Deque Bidirectional Pruning
- **The Way:** For each index $i$ with value $x$:
  1. **Rear Prune (Dominance):** Pop from rear while `nums[deque[-1]] < x`.
  2. **Intake:** Append index $i$ to rear.
  3. **Front Prune (Expiration):** Pop from front if `deque[0] < i - k + 1`.
  4. **Record Answer:** When $i \ge k - 1$, front `nums[deque[0]]` is the window maximum.

### 4. Single-Queue Cyclic Rotation Invariant (LC #225)
- **The Way:** To make a FIFO queue behave like a LIFO stack, every new element pushed must end up at the front (`q[0]`). Append $x$, then rotate all older elements behind it prior to updating size.
- **Formula:**
  $$\text{q.append}(x)$$
  $$\text{for } \_ \text{ in range}(\text{curr\_size}): \quad \text{q.append}(\text{q.popleft}())$$
  $$\text{curr\_size} \mathrel{+}= 1$$

---

## 🐍 7. Code Templates

### Template 1: Circular Queue Ring Buffer (LC #622)
```python
class MyCircularQueue:
    """Fixed-capacity circular queue using static array and modulo wrapping."""
    def __init__(self, k: int):
        self.cap = k
        self.q = [0] * k
        self.head = 0
        self.count = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.cap:
            return False
        tail = (self.head + self.count) % self.cap
        self.q[tail] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.head = (self.head + 1) % self.cap
        self.count -= 1
        return True

    def Front(self) -> int:
        return -1 if self.count == 0 else self.q[self.head]

    def Rear(self) -> int:
        if self.count == 0:
            return -1
        return self.q[(self.head + self.count - 1) % self.cap]
```

### Template 2: FIFO Sliding Time-Window Rate Limiter (LC #933)
```python
from collections import deque

class RecentCounter:
    """Tracks ping calls within sliding time window [t - 3000, t]."""
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q and self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)
```

### Template 3: Monotonic Deque Sliding Window Maximum (LC #239)
```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """Finds maximum value in every sliding window of size k using monotonic deque."""
    q = deque()  # Stores indices
    res = []
    for i, n in enumerate(nums):
        while q and nums[q[-1]] < n:
            q.pop()
        q.append(i)
        if q[0] < i - k + 1:
            q.popleft()
        if i >= k - 1:
            res.append(nums[q[0]])
    return res
```

### Template 4: Stack Using Single-Queue Cyclic Rotation (LC #225)
```python
from collections import deque

class MyStack:
    """Simulates LIFO stack using a single FIFO queue via cyclic rotation."""
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return len(self.q) == 0
```

---

## 🔬 8. Python Memory Reality: Why `list.pop(0)` is Fatal

```text
Title: CPython Memory Architecture: list vs collections.deque vs Ring Buffer
========================================================================================
1. Python list (Contiguous Dynamic Array):
   - append(x): O(1) amortized
   - pop():     O(1) from the top/end
   - pop(0):    O(N) DISASTER! Calls memmove(), shifting all N-1 pointers in RAM.
                A loop of N elements using pop(0) degrades to O(N^2) TLE!

2. collections.deque (Doubly-Linked 64-Element Block List in C):
   - append(x):    O(1) strict
   - pop():        O(1) strict
   - popleft():    O(1) FAST! Merely advances internal block index pointer.
   - q[i]:         O(N) SLOW! Requires traversing linked block nodes. Use only ends!

3. Circular Ring Buffer (Pre-allocated Array of size K):
   - enQueue(x): O(1) strict. Overwrites index via modulo arithmetic.
   - deQueue():  O(1) strict. Advances head pointer via modulo arithmetic.
   - Memory:     O(K) constant allocation. Zero garbage collection churn.
========================================================================================
```

---

## ⚠️ 9. Trap Archive

### 1. Full vs Empty Ambiguity in Modulo Pointers
- **Mistake:** Determining whether a ring buffer is full or empty solely by checking `head == tail`.
- **Why It Fails:** At start, `head == tail == 0` (empty). When $K$ items are enqueued, `tail` wraps back to `head`, so `head == tail` (full). The pointers cannot disambiguate the state.
- **10-Second Recall Fix:** Maintain an explicit integer counter `count = 0`. Check `count == 0` for empty and `count == cap` for full.

### 2. Counter-Clockwise Underflow in Circular Deque (`insertFront`)
- **Mistake:** Writing `head = (head - 1) % capacity` when stepping backward.
- **Why It Fails:** While Python's `%` handles negative numbers gracefully, in languages like C/Java `-1 % K` yields `-1`, corrupting array indexing.
- **10-Second Recall Fix:** Always add capacity before modulo: `head = (head - 1 + capacity) % capacity`.

### 3. The Double-Append Glitch in Monotonic Deques (LC #239)
- **Mistake:** Appending the index to the deque inside the initial $K-1$ buildup loop and then appending it again in the main slide loop.
- **Why It Fails:** Duplicate indices corrupt the monotonic decreasing sequence, causing stale indices to linger and trigger erroneous maximums.
- **10-Second Recall Fix:** Run a single unified loop from `i = 0` to `N - 1`, executing prune, append, expire, and record (when $i \ge k - 1$) in identical sequence.

### 4. Pre-Increment vs Post-Increment in Cyclic Queue Rotation (LC #225)
- **Mistake:** Incrementing `self.curr_size += 1` *before* rotating `self.curr_size` times.
- **Why It Fails:** Rotating $N$ times instead of $N - 1$ times cycles the new element all the way out of the front and back to the rear, leaving the queue in un-inverted FIFO order!
- **10-Second Recall Fix:** Rotate `len(q) - 1` times, or rotate `curr_size` times *before* incrementing `curr_size += 1`.

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace Source File | Archetype | 1-Line Mental Model & Key Trap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Design Circular Queue** | LC #622 | [`15_lc622_design_circular_queue.py`](../../code/queues/queue_circular/15_lc622_design_circular_queue.py) | Archetype 5: Ring Buffer | Fixed array; modulo wrapping `(head + 1) % K`; disambiguate full vs empty via `count`. |
| **02** | **Design Circular Deque** | LC #641 | [`16_lc641_design_circular_deque.py`](../../code/queues/queue_circular/16_lc641_design_circular_deque.py) | Archetype 5: Ring Buffer | Bidirectional modulo; counter-clockwise head `(head - 1 + cap) % cap`; rear via `count`. |
| **03** | **Number of Recent Calls** | LC #933 | [`17_lc933_number_of_recent_calls.py`](../../code/queues/queue_fundamentals/17_lc933_number_of_recent_calls.py) | Archetype 6: Stream Buffering | FIFO timestamp queue; pop expired timestamps outside $[t - 3000, t]$; avoid fixed maxlen. |
| **04** | **Sliding Window Maximum** | LC #239 | [`18_lc239_sliding_window_maximum.py`](../../code/queues/queue_monotonic_deque/18_lc239_sliding_window_maximum.py) | Archetype 7: Monotonic Deque | Monotonic decreasing index deque; front prune expiration, rear prune dominance. |
| **05** | **Implement Stack via Queue**| LC #225 | [`19_lc225_implement_stack_using_queues.py`](../../code/queues/queue_fundamentals/19_lc225_implement_stack_using_queues.py) | Archetype 8: Queue Simulation | Single-queue cyclic rotation: append $x$, rotate $(N - 1)$ older elements to rear. *(LC #232 owned by Stack).* |

---

## 📎 11. Variation Notes Directory

- 📘 **[Circular Queue Ring Buffer Notes](circular_queue/README.md):** LC #622, LC #641 modulo arithmetic and ring buffer hardware simulation.
- 📗 **[Queue Fundamentals & Streams Notes](queue_fundamentals/README.md):** LC #933, LC #225 FIFO mechanics, CPython block lists, and cyclic rotation.
- 📕 **[Monotonic Deque Notes](monotonic_deque/README.md):** LC #239 sliding window extrema and bidirectional candidate pruning.
