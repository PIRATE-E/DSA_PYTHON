# 🔄 Design Circular Queue (LeetCode #622) — Archetype 5: Ring Buffer

> **Problem Focus:** Design your implementation of the circular queue (ring buffer). It is a linear data structure in which the operations are performed based on FIFO principle and the last position is connected back to the first position to make a circle.  
> **Difficulty:** Medium | **Complexity Target:** $\mathcal{O}(1)$ for all operations, $\mathcal{O}(K)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted (Optimal $\mathcal{O}(1)$ runtime, $\mathcal{O}(K)$ static array memory)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Design Circular Queue - Leetcode 622 - Python](https://www.youtube.com/watch?v=aBbs3xUSirM) — Visual walk-through of modulo arithmetic and array pointer wrapping.
- 🎥 **Striver (take U forward):** [Queue Implementation using Array](https://takeuforward.org/) — Step-by-step derivation of head, tail, and size boundaries.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Audio Playback Buffers (DAC / Sound Cards):** When playing music or streaming voice in Discord, audio frames are written into a circular ring buffer in RAM by the decoding thread. The sound card's Digital-to-Analog Converter (DAC) reads frames from the head of the buffer at a strict 44.1 kHz sample rate. A circular buffer allows continuous streaming without allocating a single byte of new memory during playback.
- **Physical Metaphor (The Revolving Luggage Carousel):** Think of an airport baggage carousel with $K$ numbered bins moving in a circle. Luggage handlers place bags at the next available bin (`tail`). Passengers pick up bags from the oldest uncollected bin (`head`). If passengers are too slow, the carousel fills up and handlers must pause (`isFull`).

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Flaw of a Linear Dynamic Array
If you implement a fixed-size queue with a standard array:
- When elements are dequeued from the front, indices $[0, 1, 2, \dots]$ become empty dead space.
- Once the tail hits index $K - 1$, no new elements can be added even though the front of the array is empty!
- A **Circular Queue** reuses that empty front space by wrapping the tail pointer back to index `0` via the modulo operator: `(tail + 1) % K`.

### 2. Two Canonical Architectural Models
Both architectures achieve identical $\mathcal{O}(1)$ time:

#### Model 1: Head + Tail + Size Model (Learner's Accepted Solution)
- `head = 0`: Index of the next element to dequeue (front).
- `tail = -1`: Index of the last enqueued element (rear).
- `curr_size = 0`: Occupancy counter ($0 \le \text{curr\_size} \le K$).
- `enQueue(val)`: `tail = (tail + 1) % K; circular_queue[tail] = val; curr_size += 1`
- `deQueue()`: `head = (head + 1) % K; curr_size -= 1; return True`
- `Front()`: `circular_queue[head]` if `curr_size > 0` else `-1`
- `Rear()`: `circular_queue[tail]` if `curr_size > 0` else `-1`

#### Model 2: Head + Count Model
- Tracks only `head` and `count`, computing rear index on demand: `(head + count - 1) % K`.

---

## 👁️ Visual Model & ASCII State Trace

```text
Circular Ring Buffer of Capacity 4 (K=4):

Initial State: head = 0, count = 0, queue = [ None, None, None, None ]
is_empty = True, is_full = False

1. enQueue(10), enQueue(20), enQueue(30):
   head = 0, count = 3
   Index:     0      1      2      3
   Buffer: [ 10  |  20  |  30  | None ]
             ▲                    ▲
            head              insert_idx = (0 + 3) % 4 = 3

2. deQueue():
   head = (0 + 1) % 4 = 1, count = 2
   Index:     0      1      2      3
   Buffer: [ --  |  20  |  30  | None ]
                    ▲
                   head

3. enQueue(40), enQueue(50) -> WRAP AROUND OCCURS!
   enQueue(40) goes to idx (1 + 2) % 4 = 3
   enQueue(50) goes to idx (1 + 3) % 4 = 0! (WRAPPED TO FRONT!)
   head = 1, count = 4 (FULL!)
   Index:     0      1      2      3
   Buffer: [ 50  |  20  |  30  |  40  ]
              ▲     ▲
            tail   head
   Rear element: (head + count - 1) % 4 = (1 + 4 - 1) % 4 = 0 -> 50!
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $\mathcal{O}(1)$ for all operations (`enQueue`, `deQueue`, `Front`, `Rear`, `isEmpty`, `isFull`).
- **Space Complexity:** $\mathcal{O}(K)$ strictly fixed array space allocated upfront. Zero dynamic memory allocations during runtime.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Pre-Allocated Array Mutation Trap (`list.insert()` vs In-Place Assignment)
- **Mistake:** Calling `self.circular_queue.insert(self.tail, value)` in `enQueue()`.
- **Root Cause:** In Python, `.insert()` dynamically inserts a new element into the list, shifting all existing elements rightward and expanding the list size beyond $K$ (from 3 items to 6 items!).
- **Correct Invariant:** The array is already pre-allocated to size $K$ with `[0] * k`. Overwrite the existing slot directly via in-place index assignment: `self.circular_queue[self.tail] = value`.

### 2. Pointer Index vs Value Return Trap
- **Mistake:** Writing `return self.head` in `Front()` and `return self.tail` in `Rear()`.
- **Root Cause:** Confusing the pointer index (`head = 0`, `tail = 2`) with the actual value stored in that memory slot (`circular_queue[head] = 1`, `circular_queue[tail] = 3`).
- **Correct Invariant:** Always dereference the array index: `return self.circular_queue[self.head]` and `return self.circular_queue[self.tail]`.

### 3. Missing `return True` in Deletion Operations
- **Mistake:** Performing `head = (head + 1) % capacity` and `curr_size -= 1` but omitting the return statement in `deQueue()`.
- **Root Cause:** In Python, functions without a return statement default to `None`. The LeetCode spec expects a boolean confirmation (`True` on success, `False` on underflow).
- **Correct Invariant:** Always explicitly write `return True` at the end of successful `deQueue()` execution.

### 4. Inverted Empty-Check Truthiness
- **Mistake:** Returning `bool(self.curr_size)` in `isEmpty()`.
- **Root Cause:** When `curr_size == 0`, `bool(0)` is `False`. But an empty queue should return `True`!
- **Correct Invariant:** Use unambiguous equality: `return self.curr_size == 0` (or `not bool(self.curr_size)`).

### 5. Return Type Consistency on Empty Guards
- **Mistake:** Returning `False` in `Rear()` when `curr_size == 0`.
- **Root Cause:** Conflating boolean methods (`enQueue`, `deQueue`) with value query methods (`Front`, `Rear`).
- **Correct Invariant:** Querying an empty queue must return integer `-1`, never boolean `False`.
