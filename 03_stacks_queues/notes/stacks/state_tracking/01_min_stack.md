# 🥞 Min Stack (LeetCode #155) — Archetype 4: State Invariant Tracking

> **Problem Focus:** Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element in strict $O(1)$ constant time.  
> **Difficulty:** Medium | **Complexity Target:** $O(1)$ Time for all operations, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Min Stack - Leetcode 155 - Python](https://www.youtube.com/watch?v=qkLl7nAwDPo) — Clear breakdown of why a single variable fails and how coupled/twin stack architectures guarantee $O(1)$ minimum retrieval.
- 🎥 **Striver (take U forward):** [Design Min Stack | O(1) Time and O(1) Extra Space](https://www.youtube.com/watch?v=V09NfaGf2ao) — In-depth analysis of state tracking and handling duplicate minimums.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Telemetry Low-Watermark Tracking:** Production monitoring systems (Datadog, Prometheus) track minimum response latency and lowest available memory in active transaction pools. When transactions complete or are rolled back, the previous low-watermark must be retrieved instantly without rescanning millions of historical records.
- **Physical Metaphor (The Tagged Hotel Luggage):** Imagine dropping suitcases into a vertical luggage chute. Before dropping each bag, an inspector slaps a label on it displaying the *lightest bag in the chute so far*. When bags are lifted out (popped), the tag on the new top suitcase instantly reveals the current minimum without weighing every bag again!

---

## 🔑 Core Invariant & Mathematical Derivation

### 1. Why a Single `self.min_val` Variable Fails
If we push `[-2, 0, -3]`, `self.min_val` becomes `-3`.
When we call `pop()`, `-3` is removed.
A single variable cannot remember what the minimum was *before* `-3` was added. Restoring it would require scanning the entire stack, degrading `pop()` to $O(N)$ linear time.

### 2. The Historical State Snapshot Invariant
Every level of the stack must preserve a snapshot of the minimum element from the floor of the stack up to that height:
$$\text{State Snapshot at height } k = \min(s[0], s[1], \dots, s[k])$$

### 3. Sparse Twin Stack Architecture
Instead of storing duplicate minimums on every push (Dense 1:1 stack):
- **`push(val)`:** Always append to `main_stack`. Only append to `min_auxiliary_stack` if:
  $$\text{val} \le \text{min\_auxiliary\_stack}[-1]$$
- **`pop()`:** Always pop `main_stack`. Conditionally pop `min_auxiliary_stack` only if the removed value equals the current minimum:
  $$\text{popped\_val} == \text{min\_auxiliary\_stack}[-1] \implies \text{min\_auxiliary\_stack.pop()}$$

---

## 👁️ Visual Model & ASCII State Trace

### Trace for Operations: `push(2) -> push(0) -> push(3) -> push(0) -> pop() -> pop()`

```text
Operation  | Val | Condition (val <= min_top) | main_stack   | min_auxiliary_stack
----------------------------------------------------------------------------------
push(2)    |  2  | Empty stack (push to both) | [2]          | [2]
push(0)    |  0  | 0 <= 2 (True -> push)      | [2, 0]       | [2, 0]
push(3)    |  3  | 3 <= 0 (False -> SKIP!)    | [2, 0, 3]    | [2, 0]  <-- Space saved!
push(0)    |  0  | 0 <= 0 (True -> push dup)  | [2, 0, 3, 0] | [2, 0, 0]
pop()      |     | Popped 0 == min_top (0)    | [2, 0, 3]    | [2, 0]
pop()      |     | Popped 3 != min_top (0)    | [2, 0]       | [2, 0]
----------------------------------------------------------------------------------
getMin() returns min_auxiliary_stack[-1] -> 0 in O(1) time
```

---

## ⚡ Complexity Analysis

- **Time Complexity:**
  - `push(val)`: $O(1)$ amortized.
  - `pop()`: $O(1)$.
  - `top()`: $O(1)$.
  - `getMin()`: $O(1)$.
- **Space Complexity:** $O(N)$ auxiliary space. In the worst case (strictly decreasing sequence), the auxiliary stack stores $N$ elements; in the best case (strictly increasing sequence), it stores only 1 element!

---

## ⚠️ The Learner Pitfall Archive

### 1. The Duplicate Minimums `<` vs `<=` Trap
- **Trap:** Writing `if val < self.min_auxiliary_stack[-1]:` (strict `<`).
- **Counter-example:** Pushing `[2, 1, 1]`.
  - With `<`: `1` is only pushed once to the auxiliary stack.
  - When the first `1` is popped, the auxiliary stack pops `1`, erroneously leaving `2` as the minimum even though the second `1` is still in `main_stack`!
- **Correct Invariant:** Must use `<=` to store duplicate minimum entries.

### 2. Coupled (Tuple) vs Decoupled (Twin Stack) Trade-off
- **Coupled Tuples `(val, min_so_far)`:** Simpler mental model (single stack), but always consumes $2 \times$ memory even when numbers increase.
- **Sparse Twin Stacks:** Uses two lists, but only stores elements that establish or tie a new minimum, saving memory on typical workloads.
