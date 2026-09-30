# 🥞 Implement Queue using Stacks (LeetCode #232) — Archetype 4: State Invariant Tracking

> **Problem Focus:** Implement a First-In-First-Out (FIFO) queue using only two standard Last-In-First-Out (LIFO) stacks with amortized $O(1)$ constant time per operation.  
> **Difficulty:** Easy | **Complexity Target:** Amortized $O(1)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Implement Queue using Stacks - Leetcode 232 - Python](https://www.youtube.com/watch?v=KLlXCFG5TnA) — Clear breakdown of dual-stack mechanics, why lazy transfers preserve chronological order, and amortized $O(1)$ mathematical proof.
- 🎥 **Striver (take U forward):** [Queue Implementation using Stack | O(1) Push and Pop Operations](https://www.youtube.com/watch?v=3Et9MrMc02A) — Rigorous deconstruction of `in_stack` (push bay) and `out_stack` (pop bay) access patterns.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Hardware Adapter Interfaces & Layered Protocol Stacks:** In embedded systems and network hardware drivers, hardware buffers often provide single-ended LIFO memory access (e.g., hardware shift registers or restricted stack frames). Operating systems bridge these low-level LIFO primitives into high-level FIFO packet queues using dual-buffer staging techniques without allocating expensive circular linked buffers.
- **Physical Metaphor (The Two Pringles Cans):** Imagine having two cylindrical potato chip cans (`in_stack` and `out_stack`). When you drop chips into Can 1, the first chip you dropped sits at the very bottom. To retrieve that first chip without crushing the others, you tip Can 1 upside-down into Can 2. Now the first chip is at the top of Can 2, ready for immediate snacking! Crucially, as long as Can 2 has chips, you keep snacking from Can 2. You only pour Can 1 into Can 2 again when Can 2 is completely empty.

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. Dual Inversion Identity ($(\text{LIFO})^{-1} \times (\text{LIFO})^{-1} = \text{FIFO}$)
- A single stack reverses the input sequence:
  $$\text{Input: } [1, 2, 3] \xrightarrow{\text{Push to Stack 1}} \text{Stack 1 Top: } 3 \xrightarrow{\text{Pop}} [3, 2, 1]$$
- Pouring Stack 1 into Stack 2 reverses the sequence a second time:
  $$[3, 2, 1] \xrightarrow{\text{Push to Stack 2}} \text{Stack 2 Top: } 1 \xrightarrow{\text{Pop}} [1, 2, 3]$$
- Two sequential LIFO inversions restore original chronological FIFO arrival order.

### 2. The Lazy Transfer Invariant
- **`push(x)`:** Always append to `in_stack` in $O(1)$ time. Never touch `out_stack`.
- **`pop()` / `peek()`:**
  - If `out_stack` is **non-empty**: The oldest unconsumed item is already waiting at `out_stack[-1]`. **Do NOT touch `in_stack`!**
  - If `out_stack` is **empty**: Transfer all elements from `in_stack` to `out_stack` via a transfer loop:
    $$\text{while } \text{in\_stack}: \text{out\_stack.append}(\text{in\_stack.pop}())$$
  - Then serve the query directly from `out_stack[-1]`.

---

## 👁️ Visual Model & ASCII State Trace

### Interleaved Operations: `push(1) -> push(2) -> pop() -> push(3) -> pop() -> pop()`

```text
Action    | in_stack (Bottom ➔ Top) | out_stack (Bottom ➔ Top) | Logical FIFO View | Notes
---------------------------------------------------------------------------------------------------------
push(1)   | [1]                     | []                       | [1]               | Push into intake bay
push(2)   | [1, 2]                  | []                       | [1, 2]            | Push into intake bay
pop()     | []                      | [2] (popped 1)           | [2]               | out_stack empty -> Pour!
push(3)   | [3]                     | [2]                      | [2, 3]            | out_stack untouched!
pop()     | [3]                     | [] (popped 2)            | [3]               | out_stack non-empty -> Pop 2!
pop()     | []                      | [] (popped 3)            | []                | out_stack empty -> Pour 3!
---------------------------------------------------------------------------------------------------------
Queue is now empty. All operations obeyed FIFO ordering!
```

---

## ⚡ Complexity & Amortized $O(1)$ Proof

- **Amortized Analysis (The Accounting Method):**
  - Consider $N$ elements processed through the queue.
  - Each individual element experiences exactly 3 operations across its entire lifecycle:
    1. Pushed onto `in_stack` ($1$ step)
    2. Popped from `in_stack` and pushed onto `out_stack` ($2$ steps)
    3. Popped from `out_stack` ($1$ step)
  - Total elementary operations for $N$ elements:
    $$\text{Total Work} = 4N \implies \frac{4N}{N} = O(1) \text{ amortized per operation}$$
- **Time Complexity:**
  - `push(x)`: $O(1)$ worst-case.
  - `pop()`: $O(1)$ amortized ($O(N)$ worst-case single transfer).
  - `peek()`: $O(1)$ amortized ($O(N)$ worst-case single transfer).
  - `empty()`: $O(1)$ worst-case.
- **Space Complexity:** $O(N)$ total auxiliary space to hold $N$ elements across both stacks.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Premature Transfer Trap (Order Scrambling)
- **Trap:** Transferring `in_stack` to `out_stack` whenever new elements arrive or on every pop/peek without checking `if not out_stack:`.
- **Failure Mode:** If `out_stack` already contains `[2]` and `in_stack` contains `[3]`, transferring prematurely places `3` on top of `2` in `out_stack` (`[2, 3]`), causing `3` to be popped before `2`, completely corrupting FIFO order!
- **Invariant:** Only spill `in_stack` $\to$ `out_stack` when `out_stack` is completely empty.

### 2. The Partial `empty()` Check
- **Trap:** Writing `return len(self.in_stack) == 0` or checking only one stack.
- **Failure Mode:** Items may be temporarily residing entirely in `out_stack` while `in_stack` is empty, falsely reporting that the queue is empty.
- **Invariant:** The queue is empty if and only if **both** stacks are empty:
  $$\text{empty} \iff (\text{len}(\text{in\_stack}) == 0) \land (\text{len}(\text{out\_stack}) == 0)$$

### 3. Redundant Transfer Logic Duplication
- **Trap:** Copy-pasting the `while in_stack:` loop into both `pop()` and `peek()`.
- **Refactoring Insight:** `pop()` can simply call `self.peek()` first to trigger the transfer if necessary, then call `self.out_stack.pop()`.
