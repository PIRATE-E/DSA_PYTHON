# 🥞 Implement Stack using Queues (LeetCode #225) — Archetype 8: Queue State Simulation

> **Problem Focus:** Implement a Last-In-First-Out (LIFO) stack using standard First-In-First-Out (FIFO) queue primitives.  
> **Difficulty:** Easy | **Complexity Target:** $\mathcal{O}(N)$ Push, $\mathcal{O}(1)$ Pop/Top, $\mathcal{O}(N)$ Space (Single-Queue Rotation)  
> **Official LeetCode Benchmark:** 🟢 Accepted (Optimal $\mathcal{O}(N)$ Push, $\mathcal{O}(1)$ Pop/Top)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Implement Stack using Queues - Leetcode 225 - Python](https://www.youtube.com/watch?v=rW4vm0-DLYc) — Step-by-step walkthrough of single-queue cyclic rotation vs dual-queue transfer.
- 🎥 **Striver (take U forward):** [Implement Stack using Queue](https://takeuforward.org/) — Structural invariant derivation and time complexity tradeoff.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Hardware Stream Transceiver Adaptation:**
  In embedded systems and network routers, certain hardware packet buffers only provide a unidirectional FIFO stream interface (ingress queue). When higher-level software algorithms require LIFO undo backtracking or recursive call unwind semantics, engineers wrap the hardware FIFO buffer in a cyclic rotation driver that presents a LIFO stack interface without extra physical memory.
- **Physical Metaphor (The Single-Line Carousel / Revolving Cylinder):**
  Imagine a single customer service line where people can only exit from the front and join at the back. When a VIP customer (the newest arrival) arrives and must be served first (LIFO order), the attendant places the VIP at the back of the line, then has every existing person at the front step out and re-join the line behind the VIP! After everyone cycles through, the VIP is standing at the very front of the line, ready to be popped first!

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The LIFO vs FIFO Inversion Problem
- A **Stack** pops the **newest** element.
- A **Queue** dequeues the **oldest** element.
To make a Queue behave like a Stack, the newest element must always reside at the **Front** of the Queue (`queue[0]`).

---

### 2. Single-Queue Cyclic Rotation ($\mathcal{O}(N)$ Push, $\mathcal{O}(1)$ Pop)
Instead of allocating two separate queues, we can achieve full LIFO behavior using a single queue:

1. **Push Step 1 (Enqueue New Arrival):**
   Append the new element $x$ to the rear:
   $$\text{queue}.\text{append}(x)$$
   *(The new element is currently at the back of the queue).*

2. **Push Step 2 (Cyclic Rotation):**
   Rotate all older elements ($\text{count} = \text{len}(\text{queue}) - 1$) by popping them from the front and appending them to the rear:
   $$\text{for } \_ \text{ in range}(\text{len}(\text{queue}) - 1): \quad \text{queue}.\text{append}(\text{queue}.\text{popleft}())$$
   *(Now, the newly pushed element $x$ sits at the front of the queue!).*

3. **Pop & Top ($\mathcal{O}(1)$):**
   - $\text{pop}(): \text{return } \text{queue}.\text{popleft}()$
   - $\text{top}(): \text{return } \text{queue}[0]$
   - $\text{empty}(): \text{return } \text{len}(\text{queue}) == 0$

---

## 👁️ Visual Model & ASCII State Trace

```text
Single-Queue Cyclic Rotation Simulation:
========================================================================================

1. push(1):
   Append 1 -> Queue: [ 1 ]
   Rotate 0 elements -> Queue: [ 1 ] (Front/Top is 1)

2. push(2):
   Step A: Append 2 to tail -> Queue: [ 1 , 2 ]
   Step B: Rotate older 1 element:
           popleft() 1 -> Queue: [ 2 ]
           append() 1  -> Queue: [ 2 , 1 ]
   Front/Top is 2! (LIFO preserved!)

3. push(3):
   Step A: Append 3 to tail -> Queue: [ 2 , 1 , 3 ]
   Step B: Rotate older 2 elements:
           Rotation 1: popleft() 2, append(2) -> Queue: [ 1 , 3 , 2 ]
           Rotation 2: popleft() 1, append(1) -> Queue: [ 3 , 2 , 1 ]
   Front/Top is 3! (LIFO preserved!)

4. top():
   Query queue[0] -> 3! (O(1) time)

5. pop():
   queue.popleft() -> returns 3.
   Remaining Queue: [ 2 , 1 ] (Next Top is 2!)
========================================================================================
```

---

## ⚡ Complexity Analysis

| Operation | Time Complexity | Queue Operations Used |
| :--- | :--- | :--- |
| **`push(x)`** | $\mathcal{O}(N)$ linear | 1 `append` + $(N - 1)$ `popleft()` + $(N - 1)$ `append()` |
| **`pop()`** | $\mathcal{O}(1)$ constant | 1 `popleft()` |
| **`top()`** | $\mathcal{O}(1)$ constant | Direct peek `queue[0]` |
| **`empty()`** | $\mathcal{O}(1)$ constant | Length check `len(queue) == 0` |
| **Space** | $\mathcal{O}(N)$ linear | Stored in a single `collections.deque` |

---

## ⚠️ The Learner Pitfall Archive

### 1. Breaking the Queue-Only Operations Restriction
- **Trap:** Calling `queue[-1]` or `queue.pop()` (stack operations on the deque).
- **Root Cause:** In Python, `collections.deque` supports both queue and stack methods. However, the interview prompt states: *"You must use only standard operations of a queue -- which means only push to back, peek/pop from front, size, and is empty"*.
- **Correct Invariant:** Only use `append()` (push to back), `popleft()` (pop from front), `q[0]` (peek front), and `len(q)`.

### 2. Off-by-One in Rotation Count
- **Trap:** Rotating $\text{len}(Q)$ times instead of $\text{len}(Q) - 1$ times.
- **Root Cause:** Rotating $N$ times moves the newly appended element out of the front and cycles it all the way back to the rear, leaving the queue in its original un-inverted order!
- **Correct Invariant:** Rotate exactly $N - 1$ times so the newly appended element stops at index 0.

### 3. The Pre-Increment vs Post-Increment Rotation Invariant
- **Trap:** Incrementing `self.curr_size += 1` *before* running `for _ in range(self.curr_size): q.append(q.popleft())`.
- **Root Cause:** If size is incremented to $N$ first, a loop over `range(self.curr_size)` rotates $N$ times instead of $N - 1$ times! This cycles the newly pushed element all the way out of the front and back to the rear, completely breaking LIFO order.
- **Correct Invariant:** Either rotate `len(q) - 1` times explicitly, or rotate `self.curr_size` times *before* executing `self.curr_size += 1`, ensuring exactly $N - 1$ older elements are transferred behind the new arrival.
