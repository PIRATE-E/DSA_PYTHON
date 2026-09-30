# 🥞 Next Greater Element II (LeetCode #503) — Archetype 3A: Circular Monotonic Stack

> **Problem Focus:** Given a circular integer array `nums`, return the next greater number for every element in `nums`. If it does not exist, return `-1`.  
> **Difficulty:** Medium | **Complexity Target:** $O(N)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted (23 ms, 23.24 MB)

---

## 📺 Recommended Learning Video Sources

- 🎥 **take U forward (Striver):** [Next Greater Element II | Monotonic Stack | Leetcode 503](https://www.youtube.com/watch?v=Du881K7JTT8) — Detailed derivation of the circular array simulation using virtual doubling and monotonic stack.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Real-World Hook (Circular Ring Buffers in OS & Networking):** Operating systems and network device drivers use fixed-size circular ring buffers to handle high-throughput incoming packet queues. When monitoring latency or detecting traffic spikes (e.g., finding the first packet that exceeded a processing threshold after a burst), the buffer wraps around seamlessly from tail to head.
- **Physical Metaphor (The Traffic Roundabout / Carousel):** Imagine a single-lane circular traffic roundabout with cars of different heights. If you are a sedan looking for a truck taller than you, you check the cars in front of you. If you reach the exit where you entered and haven't seen one yet, you don't stop; you make one more lap around the circle. If you complete a second lap and reach your starting point without finding a taller car, then none exists in the entire circle!

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Circular Wrap-Around Challenge
In a standard linear array, elements near the end (like `nums[N - 1]`) have no future elements to look at. In a circular array, `nums[N - 1]` wraps around to inspect `nums[0], nums[1], \dots, nums[N - 2]`.
A naive brute force would scan up to $N - 1$ steps forward with modulo arithmetic for every element, taking:
$$O(N^2) \text{ operations}$$
For $N = 10^4$, $N^2 = 10^8$ operations, which risks a **Time Limit Exceeded (TLE)** error.

### 2. Physical Concatenation ($O(N)$ Memory) vs Virtual Doubling ($O(1)$ Memory)
To search circularly, the array repeats once:
$$\text{Logical Circular Stream: } [a_0, a_1, \dots, a_{n-1}, a_0, a_1, \dots, a_{n-1}]$$
- **Physical Concatenation (`nums + nums`):** Allocates a brand new list of size $2N$ on the heap, copying all elements. This wastes $O(N)$ auxiliary memory.
- **Virtual Doubling (Modulo Indexing):** We iterate a loop from $i = 0$ to $2N - 1$ and map to original indices via:
  $$\text{actual\_inx} = i \pmod N$$
  $$\text{curr\_val} = \text{nums}[i \pmod N]$$
  This simulates the doubled array with zero extra heap allocations!

### 3. The Two-Pass Role Asymmetry
Why do we NOT push elements during the second pass ($i \ge N$)?
- **Pass 1 ($0 \le i < N$): Both Searchers and Resolvers**
  Every element in the original array needs an answer. It acts as a **searcher** (pushed to the stack to wait for a greater neighbor) and a **resolver** (evicts smaller elements from the stack).
- **Pass 2 ($N \le i < 2N$): Resolvers Only**
  Elements in the second pass are only re-visiting the array to resolve leftover searchers stranded on the stack from Pass 1. They have already had their chance to be searchers; pushing them again would create duplicate ghost entries.

### 4. Differences from Daily Temperatures (LeetCode #739)

| Feature | Daily Temperatures (LC #739) | Next Greater Element II (LC #503) |
| :--- | :--- | :--- |
| **Output Type** | Day distance ($\text{curr\_inx} - \text{smaller\_inx}$) | Actual value ($\text{nums}[\text{actual\_inx}]$) |
| **Unresolved Default** | `0` (no warmer day) | `-1` (no greater element) |
| **Loop Boundary** | Linear ($N$ steps) | Circular Virtual Doubling ($2N$ steps) |
| **Push Condition** | Every step ($i < N$) | Pass 1 only ($i < N$) |

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `nums = [1, 2, 1]` ($N = 3$, $2N = 6$)

```text
Initial Result Array: res = [-1, -1, -1]
Virtual Loop: i from 0 to 5

i | actual_inx | val | Stack Before Eviction | Eviction Action (curr_val > nums[stack[-1]]) | Push Action | res Array State
-----------------------------------------------------------------------------------------------------------------------
0 | 0          | 1   | [ ]                   | None                                        | Push 0      | [-1, -1, -1]
1 | 1          | 2   | [ 0 ]                 | 2 > nums[0](1) ➔ Pop 0: res[0] = 2          | Push 1      | [ 2, -1, -1]
2 | 2          | 1   | [ 1 ]                 | 1 < nums[1](2) ➔ None                       | Push 2      | [ 2, -1, -1]
=== END OF PASS 1 (All searchers pushed: stack = [1, 2]) ===
3 | 0          | 1   | [ 1, 2 ]              | 1 == nums[2](1) ➔ None (strict > required)  | (i >= 3: No push) | [ 2, -1, -1]
4 | 1          | 2   | [ 1, 2 ]              | 2 > nums[2](1) ➔ Pop 2: res[2] = 2          | (i >= 3: No push) | [ 2, -1,  2]
  |            |     |                       | 2 == nums[1](2) ➔ Stop eviction             |             |
5 | 2          | 1   | [ 1 ]                 | 1 < nums[1](2) ➔ None                       | (i >= 3: No push) | [ 2, -1,  2]
-----------------------------------------------------------------------------------------------------------------------
End of Loop: Stack contains [1] (nums[1] = 2 is the maximum element, never evicted).
Final Result: [2, -1, 2]
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N)$ linear time. The virtual loop runs $2N$ iterations. Each index $0 \dots N-1$ is pushed onto the stack at most once (during Pass 1) and popped at most once. Total stack operations $\le 2N$.
- **Space Complexity:** $O(N)$ auxiliary stack space. In the worst case (strictly decreasing array like `[5, 4, 3, 2, 1]`), the stack holds $N$ indices at the end of Pass 1.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Physical Concatenation Trap
- **Trap:** Writing `doubled = nums + nums` and running a linear scan over `len(doubled)`.
- **Consequence:** Allocates unnecessary heap memory and requires slicing or trimming the output array back to length $N$.
- **Rule:** Use virtual doubling: `for i in range(2 * n): actual_inx = i % n`.

### 2. The Second-Pass Push Trap
- **Trap:** Unconditionally appending `stack.append(actual_inx)` on every step $0 \le i < 2N$.
- **Consequence:** Pass 2 re-pushes indices into the stack. Those second-pass indices can never find a next greater element (since the loop ends at $2N$), leaving them stuck on the stack and corrupting state.
- **Rule:** Only push candidates during Pass 1: `if i < n: stack.append(actual_inx)`.

### 3. The Default Initialization Trap
- **Trap:** Initializing `result = [0] * n` like Daily Temperatures.
- **Consequence:** Elements that have no greater element in the circle are incorrectly reported as `0` instead of `-1`. If `0` is a valid number in the input (e.g. `nums = [-1, 0, -2]`), `0` is ambiguous.
- **Rule:** Always pre-fill with the specified missing sentinel: `result = [-1] * n`.

### 4. Ghost Candidates & The Second-Pass Registration Hazard
- **Trap:** Forgetting that an element's candidate registration window closes after index $N - 1$.
- **Consequence:** Re-registering an element in Pass 2 turns it into a "ghost candidate" that can trigger duplicate pop/write cycles or linger uselessly on the stack.
- **Rule:** An element is registered as a searcher **once and only once**. Pass 2 exists solely for eviction (resolving waiting searchers).

### 5. Python Memory & Runtime Equivalence (`nums * 2` vs `range(2 * n)`)
- **Insight:** On LeetCode with $N = 10^4$, both physical concatenation (`nums * 2`) and virtual doubling (`range(2 * n)`) produced identical performance (**23 ms, 23.24 MB**).
- **Why:** In CPython, duplicating an array of $10^4$ integer references requires $\approx 80 \text{ KB}$ of RAM, which falls well within the base memory footprint of the Python interpreter runtime. However, virtual doubling is architecturally superior because it guarantees $O(1)$ auxiliary input space across systems programming languages (C, Rust, C++) and scales to $N = 10^8$ without memory spikes.
