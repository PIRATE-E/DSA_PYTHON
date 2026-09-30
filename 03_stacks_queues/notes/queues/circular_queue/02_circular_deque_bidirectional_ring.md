# 🔄 Design Circular Deque (LeetCode #641) — Archetype 5: Bidirectional Ring Buffer

> **Problem Focus:** Design your implementation of the circular double-ended queue (deque). Operations must support insertion and deletion at both the front and rear ends in constant time.  
> **Difficulty:** Medium | **Complexity Target:** $\mathcal{O}(1)$ for all 8 operations, $\mathcal{O}(K)$ static array space  
> **Official LeetCode Benchmark:** 🟢 Accepted (Optimal $\mathcal{O}(1)$ runtime, $\mathcal{O}(K)$ static array memory)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Design Circular Deque - Leetcode 641 - Python](https://www.youtube.com/watch?v=WJhlbmecnpE) — Walkthrough of bidirectional array indexing and pointer movement.
- 🎥 **Striver (take U forward):** [Deque Implementation using Arrays & Doubly Linked List](https://takeuforward.org/) — Invariant derivation for bidirectional boundaries.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Multi-Core Work-Stealing Schedulers (Go Runtime & Tokio Rust):** In high-concurrency systems, each worker thread manages a circular deque of pending asynchronous tasks. The local thread pushes and pops from the front for cache locality (hot LIFO stack), while idle peer threads steal work from the rear (fair FIFO queue).
- **Physical Metaphor (The Two-Way Train Track Loop):** Imagine a circular train track with engines at both ends. Freight cars can be coupled or uncoupled from either the locomotive at the front or the caboose at the rear without turning the train around.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Bidirectional Modulo Principle
While a standard circular queue only advances forward clockwise, a circular deque requires bidirectional movement:

- **Clockwise (Moving Forward / Advancing):**
  Used by `deleteFront()` and `insertLast()`:
  $$\text{next\_idx} = (\text{curr\_idx} + 1) \pmod{\text{capacity}}$$

- **Counter-Clockwise (Moving Backward / Retreating):**
  Used by `insertFront()` and `deleteLast()`:
  $$\text{prev\_idx} = (\text{curr\_idx} - 1 + \text{capacity}) \pmod{\text{capacity}}$$
  *(Adding `capacity` ensures negative offsets wrap into valid positive array indices across all programming languages).*

---

### 2. The Unified State Tracker Model
Tracking `head`, `curr_size`, and `capacity` eliminates pointer synchronization hazards:

| Operation | Invariant Action | Pointer Update | Array Mutation |
| :--- | :--- | :--- | :--- |
| **`insertFront(val)`** | Step `head` counter-clockwise | `head = (head - 1 + cap) % cap` | `circular_queue[head] = val`<br>`curr_size += 1` |
| **`insertLast(val)`** | Write after tail, keep `head` | No change to `head` | `idx = (head + curr_size) % cap`<br>`circular_queue[idx] = val`<br>`curr_size += 1` |
| **`deleteFront()`** | Advance `head` clockwise | `head = (head + 1) % cap` | `curr_size -= 1` |
| **`deleteLast()`** | Decrement occupancy count | No change to `head` | `curr_size -= 1` |
| **`getFront()`** | Query active front | None | `circular_queue[head]` |
| **`getRear()`** | Query active rear | None | `circular_queue[(head + curr_size - 1) % cap]` |

---

## 👁️ Visual Model & ASCII State Trace

```text
Circular Deque of Capacity K = 4:
Initial State: head = 0, curr_size = 0, buffer = [ -- , -- , -- , -- ]

1. insertLast(10) -> Writes to idx (0 + 0) % 4 = 0:
   Buffer: [ 10  | --  | --  | --  ], head = 0, curr_size = 1

2. insertLast(20) -> Writes to idx (0 + 1) % 4 = 1:
   Buffer: [ 10  | 20  | --  | --  ], head = 0, curr_size = 2

3. insertFront(30) -> Steps head backward: (0 - 1 + 4) % 4 = Slot 3!
   Buffer: [ 10  | 20  | --  | 30  ], head = 3, curr_size = 3
             ▲                 ▲
            idx 0             HEAD (idx 3)

4. getRear() -> rear_idx = (3 + 3 - 1) % 4 = 5 % 4 = Slot 1 -> 20!
   getFront() -> buffer[head] = buffer[3] -> 30!

5. deleteLast() -> curr_size becomes 2. Active elements: [30 (head), 10]
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** Strictly $\mathcal{O}(1)$ for all 8 operations.
- **Space Complexity:** Strictly $\mathcal{O}(K)$ static array memory allocated once.

---

## ⚠️ The Learner Pitfall Archive

### 1. Counter-Clockwise Negative Index Modulo
- **Trap:** Writing `(head - 1) % capacity` without adding `capacity`.
- **Root Cause:** In Python, `-1 % 4` evaluates to `3`, but in languages like C++, Java, or Go, `(-1) % 4` returns `-1`, triggering an array out-of-bounds crash.
- **Correct Invariant:** Universal formula: `(head - 1 + capacity) % capacity`.

### 2. Independent vs Relative Rear Pointers
- **Trap:** Tracking separate `head` and `tail` pointers and failing to synchronize them when the deque transitions from empty to 1 element.
- **Correct Invariant:** Deriving the rear index as `(head + curr_size - 1) % capacity` completely avoids separate `tail` tracking bugs!

### 3. The Decrement Assignment Typo Trap (`curr_size = -1` vs `curr_size -= 1`)
- **Mistake:** Writing `self.curr_size = -1` inside `deleteFront()`.
- **Root Cause:** Accidental omission of the minus operator turned an in-place decrement into a direct assignment of negative one. Subsequent insertions incremented `-1` to `0`, causing non-empty queues to falsely report `isEmpty() == True`.
- **Correct Invariant:** Always use augmented decrement: `self.curr_size -= 1` (or `self.curr_size = self.curr_size - 1`).
