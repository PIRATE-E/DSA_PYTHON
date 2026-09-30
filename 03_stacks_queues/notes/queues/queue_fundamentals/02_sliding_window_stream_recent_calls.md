# ⏱️ Number of Recent Calls (LeetCode #933) — Archetype 6: FIFO Stream Buffering

> **Problem Focus:** Count the number of requests received within the last 3000 milliseconds on a streaming time series.  
> **Difficulty:** Easy | **Complexity Target:** Amortized $\mathcal{O}(1)$ time per `ping()`, $\mathcal{O}(W)$ space where $W$ is the maximum requests in any 3000ms window  
> **Official LeetCode Benchmark:** 🟢 Accepted (Optimal Amortized $\mathcal{O}(1)$ time, $\mathcal{O}(W)$ space)

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Number of Recent Calls - Leetcode 933 - Python](https://www.youtube.com/watch?v=y9e4aBq0w0w) — Analysis of sliding time window expiration using queue FIFO mechanics.
- 🎥 **Kevin Naughton Jr.:** [LeetCode 933. Number of Recent Calls Explained](https://www.youtube.com/watch?v=0h9Vp1X_U3g) — Visualizing window sliding and constant time queue operations.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **API Gateway Rate Limiting (Cloudflare / GitHub / Stripe API):**
  Production APIs enforce rate limits like "maximum 100 requests per minute". To enforce this without storing millions of past logs forever, gateways maintain a sliding time window queue. Old requests older than $(t - \text{limit\_window})$ are expired from the front in constant time.
- **Physical Metaphor (The Timed Security Turnstile):**
  Imagine an amusement park queue where each visitor receives a wristband stamped with their entry second. A scanner periodically checks the front of the line: if a visitor's wristband shows a time older than 3000 milliseconds ago, they are discharged from the line. Because people enter in chronological order (time moves strictly forward), the oldest wristbands are always at the very front of the line.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Monotonic Time Invariant
The problem guarantees that every incoming timestamp $t$ is strictly greater than the previous call:
$$t_1 < t_2 < t_3 < \dots < t_N$$

Because time is strictly monotonically increasing:
- New elements are **always appended to the Rear (Tail)** of the queue.
- Old elements are **always expired from the Front (Head)** of the queue.
- No sorting or binary searching is ever required!

---

### 2. The Inclusive Window Boundary
For an incoming ping at timestamp $t$, the valid observation window is:
$$[t - 3000, \, t]$$

Any previously recorded timestamp $t_{\text{old}}$ is expired if and only if:
$$t_{\text{old}} < t - 3000$$

Eviction rule:
While the queue is non-empty and the front element is strictly less than $(t - 3000)$, pop it from the front:
$$\text{while } Q \text{ and } Q[0] < t - 3000 \implies Q.\text{popleft}()$$

Once all expired elements are evicted, the count of active recent calls is simply:
$$\text{result} = \text{len}(Q)$$

---

## 👁️ Visual Model & ASCII State Trace

```text
Time Window: [t - 3000, t]
Trace of Calls: ping(1), ping(100), ping(3001), ping(3002)

1. ping(1):
   Window: [1 - 3000, 1] = [-2999, 1]
   Queue:  [ 1 ]
   Result: 1

2. ping(100):
   Window: [100 - 3000, 100] = [-2900, 100]
   Queue:  [ 1 , 100 ]
   Result: 2

3. ping(3001):
   Window: [3001 - 3000, 3001] = [1, 3001]
   Front element is 1. Is 1 < 1? NO (Inclusive boundary!). Keep 1!
   Queue:  [ 1 , 100 , 3001 ]
   Result: 3

4. ping(3002):
   Window: [3002 - 3000, 3002] = [2, 3002]
   Front element is 1. Is 1 < 2? YES! -> EVICT 1!
   New front is 100. Is 100 < 2? NO! Stop eviction.
   Queue:  [ 100 , 3001 , 3002 ]
   Result: 3
```

---

## ⚡ Complexity Analysis

- **Time Complexity:**
  - Amortized $\mathcal{O}(1)$ per call.
  - Across $N$ total calls to `ping()`, each timestamp is appended to the queue exactly once and popped from the queue at most once. Total operations across $N$ calls $\le 2N$, yielding an amortized constant time per operation.
- **Space Complexity:**
  - $\mathcal{O}(W)$ where $W$ is the maximum number of requests arriving within any 3000ms interval (bounded by $\min(N, 3001)$ under integer timestamps).

---

## ⚠️ The Learner Pitfall Archive

### 1. The Python `list.pop(0)` Performance Catastrophe
- **Trap:** Using a standard Python `list` and calling `self.records.pop(0)`.
- **Root Cause:** In Python, `list` is a contiguous dynamic array. Popping index 0 forces every remaining element in memory to shift left by 1 position, turning each eviction into $\mathcal{O}(K)$ time, leading to $\mathcal{O}(N \times K)$ worst-case time and potential Time Limit Exceeded (TLE).
- **Correct Invariant:** Always use `collections.deque` with `popleft()`, which runs in guaranteed $\mathcal{O}(1)$ time.

### 2. Off-by-One Boundary Condition (`<` vs `<=`)
- **Trap:** Writing `while q and q[0] <= t - 3000`.
- **Root Cause:** The interval is inclusive: $[t - 3000, t]$. An element with timestamp exactly equal to $t - 3000$ is STILL valid. Using `<=` prematurely evicts valid boundary elements.
- **Correct Invariant:** Evict only if strictly less: `while q and q[0] < t - 3000`.

### 3. The `maxlen=3000` Silent Eviction Trap
- **Trap:** Initializing `deque(maxlen=3000)`.
- **Root Cause:** In an inclusive integer interval $[t - 3000, t]$, the maximum count of distinct millisecond timestamps is $t - (t - 3000) + 1 = 3001$. Setting `maxlen=3000` forces CPython to silently discard the earliest valid timestamp on the 3001st burst arrival.
- **Correct Invariant:** Use unbounded `collections.deque()` and let the `while` eviction loop govern dynamic window boundaries.

