# 🪟 Variable-Size Sliding Window: Production Engineering & Algorithmic Blueprint

> **Synthesized via Google NotebookLM RAG Pipeline**  
> **Target Notebook:** `DSA - Variable Sliding Window Pattern` (`77801964-31ea-438b-be47-1651b9d40c34`)  
> **Source Corpus:** 69 Research Sources (Systems Engineering RFCs, Distributed Rate Limiter Papers, Netflix Concurrency Specs, LeetCode Core Invariants).

---

## Executive Summary

The **Variable-Size Sliding Window** pattern is an $O(N)$ algorithmic strategy for processing continuous sequential data by dynamically adjusting the boundaries $[L, R]$ of an active observation sub-segment. Unlike fixed-size windows that maintain a static width $K$, variable-size windows expand or contract in direct response to dynamic constraints, resource limits, or invariant validation.

In distributed systems and network architectures, this dynamic elasticity forms the core backbone of **TCP Congestion Control ($cwnd$)**, **Adaptive Concurrency Limiters (Netflix `concurrency-limits`)**, **Distributed API Rate Limiters (Redis Sliding Window Log & Counter)**, and **Packet Inspection Buffers**.

```
                           DYNAMIC WINDOW ADAPTATION
                           
      [ L ----------------------> R ]        Constraint Satisfied / Expanding
                                  +--> [R+1] (Expand to capture elements)
                                  
      [ L ----------------------> R ]        Constraint Violated / Min Searching
        +--> [L+1]                           (Shrink to restore invariant / minimize)
```

---

## 1. Production Engineering Case Studies

### 1.1. Network Transport: TCP Flow Control ($rwnd$) vs Congestion Control ($cwnd$)

TCP uses dual sliding windows to prevent both receiver buffer overrun and intermediate network link saturation.

```mermaid
sequenceDiagram
    autonumber
    participant Sender
    participant Network as Network Queue (Bottleneck)
    participant Receiver as Receiver Buffer
    
    Sender->>Receiver: Data Packets (Window = min(cwnd, rwnd))
    Receiver-->>Sender: ACK + Window Advertisement (rwnd update)
    Note over Sender: If rwnd shrinks -> Sender contracts right edge
    Note over Sender: If ACK received without loss -> Sender expands cwnd (AIMD)
    Note over Sender: If Packet Loss / Timeout -> Sender shrinks cwnd by 50% (Multiplicative Decrease)
```

1. **Flow Control ($rwnd$ - Receiver Window):**
   - **Mechanism:** The receiver explicitly advertises its available buffer space via the `TCP Window Size` header field.
   - **Dynamic Windowing:** As the application reads from the socket buffer, $rwnd$ expands; if the application lags and buffer fills, $rwnd$ shrinks to $0$ (Zero Window Probe state).

2. **Congestion Control ($cwnd$ - Congestion Window):**
   - **Additive Increase / Multiplicative Decrease (AIMD):**
     $$\text{On ACK:} \quad cwnd \leftarrow cwnd + \frac{1}{cwnd} \quad (\text{Additive Increase})$$
     $$\text{On Loss:} \quad cwnd \leftarrow cwnd \times 0.5 \quad (\text{Multiplicative Decrease})$$
   - **Vegas & BBR Protocols:** Measure round-trip time ($RTT$) queues directly rather than relying on packet loss, contracting the sending window as soon as queuing delay exceeds baseline $RTT_{min}$.

---

### 1.2. Distributed Rate Limiting in Redis: Sliding Window Log vs Counter

When building API rate limiters (e.g., $100\text{ req}/\text{minute}$ ), naive fixed-window limiters suffer from boundary burst vulnerabilities (allowing $2\times$ traffic at the boundary minute). Distributed architectures utilize variable sliding window models.

```
Fixed Window Trap:
   [ Minute 0:59 (100 reqs) ] | [ Minute 1:01 (100 reqs) ]  --> 200 reqs in 2 seconds! (Boundary Burst)

Sliding Window Log:
                 |<----------- 60s Sliding Frame ----------->|
   --[t1]--[t2]------[t3]--------[t4]-----------[t5]--------------[t_now]-->
   (Purge timestamps < t_now - 60s using ZREMRANGEBYSCORE, evaluate ZCARD <= Limit)
```

#### A. Sliding Window Log (Exact via Redis `ZSET`)
- **Mechanism:** Every request timestamp is stored as both score and member in a Redis Sorted Set (`ZSET`).
- **Algorithm:**
  1. `ZREMRANGEBYSCORE key 0 (now - window_size)` (Contraction: drop expired events).
  2. `ZCARD key` (Inspect current window size).
  3. If `card < limit`, execute `ZADD key now now` and `EXPIRE key window_size`.
- **Trade-off:** High precision, but memory complexity is $O(M)$ per client where $M$ is total request count.

#### B. Sliding Window Counter (Memory-Optimized Approximation)
- **Mechanism:** Maintains two simple string counters: current window count and previous window count.
- **Formula:**
  $$\text{Estimated Count} = \text{Count}_{prev} \times \left(1 - \frac{t_{current}}{\text{Window}_{size}}\right) + \text{Count}_{curr}$$
- **Atomic Lua Script with Cluster Hash Tags:**
```lua
-- KEYS[1] = {user:123}:curr, KEYS[2] = {user:123}:prev
local current_key = KEYS[1]
local previous_key = KEYS[2]
local max_requests = tonumber(ARGV[1])
local window_seconds = tonumber(ARGV[2])
local elapsed_ratio = tonumber(ARGV[3]) -- (now % window) / window

local prev_count = tonumber(redis.call('GET', previous_key) or '0')
local curr_count = tonumber(redis.call('GET', current_key) or '0')

local estimated = prev_count * (1 - elapsed_ratio) + curr_count

if estimated >= max_requests then
    return 0 -- Rejected (Rate limit exceeded)
end

local new_count = redis.call('INCR', current_key)
if new_count == 1 then
    redis.call('EXPIRE', current_key, window_seconds * 2)
end
return 1 -- Allowed
```
- **Trade-off:** $O(1)$ constant memory (~16 bytes per user), eliminating memory explosion in multi-million user systems.

---

### 1.3. Netflix Adaptive Concurrency Limits & Little's Law

Rather than configuring static thread pool sizes that cause cascading thread starvation when downstream dependencies slow down, Netflix's `concurrency-limits` dynamically regulates in-flight requests using Little's Law:

$$\text{Concurrency Limit} = \text{Average Throughput (RPS)} \times \text{Average Latency (RTT)}$$

```mermaid
graph TD
    A[Incoming Request] --> B{In-Flight < Dynamic Limit?}
    B -- Yes --> C[Process Request & Sample RTT]
    B -- No --> D[Shed Load / 503 / Fast Drop]
    C --> E[Compute Queue Gradient]
    E --> F[Vegas Formula: Limit adjustment]
    F --> G[New Dynamic Sliding Limit]
```

- **Vegas Queue Estimation:**
  $$\text{Queue}_{\text{size}} = \text{Limit}_{\text{current}} \times \left(1 - \frac{RTT_{\text{noLoad}}}{RTT_{\text{actual}}}\right)$$
  - If $\text{Queue}_{\text{size}} < \alpha$: increment limit by $1$ (expand window).
  - If $\text{Queue}_{\text{size}} > \beta$: decrement limit by $1$ (contract window to shed load).
- **Gradient2 Algorithm:** Uses exponential moving average ratios $\frac{EMA_{long}}{EMA_{short}}$ to anticipate queuing spikes and contract concurrency windows before latency breaches SLA boundaries.

---

### 1.4. Elastic Streaming & Telemetry Buffers (Tetrys & RED-FEC)

- **Tetrys Network Coding:** Maintains an elastic sliding window over outgoing media frames. Forward Error Correction (FEC) packets are generated on-the-fly across the active window. As receiver ACK feedback arrives, acknowledged frames are flushed from the window, dynamically sizing the encoding window to match channel loss rates.
- **RED-FEC (Random Early Detection FEC):** Dynamically scales redundancy packet generation against buffer depth. If telemetry ingress buffer depth grows, the FEC coding window shrinks to prioritize raw data transmission over redundancy.

---

## 2. Core Mental Model & Loop Invariants

### 2.1. The Sliding Window Archetypes

All variable sliding window problems fall into one of two fundamental archetypes:

```
┌──────────────────────────────────────────────┬──────────────────────────────────────────────┐
│       ARCHETYPE A: LONGEST / MAXIMUM         │        ARCHETYPE B: SHORTEST / MINIMUM       │
├──────────────────────────────────────────────┼──────────────────────────────────────────────┤
│ Goal: Find MAX window satisfying valid rule  │ Goal: Find MIN window satisfying target rule │
│ Expansion: R advances, adding new element    │ Expansion: R advances to satisfy condition   │
│ Contraction Trigger: Window becomes INVALID  │ Contraction Trigger: Window becomes VALID    │
│ Shrink Goal: Restore validity (while invalid)│ Shrink Goal: Minimize width (while valid)    │
│ Result Update: OUTSIDE shrink loop           │ Result Update: INSIDE shrink loop            │
│ (Window is guaranteed valid after loop)      │ (Window is valid during shrink iteration)    │
└──────────────────────────────────────────────┴──────────────────────────────────────────────┘
```

---

### 2.2. Algorithmic Templates (Python 3.13+)

#### Template A: Longest / Maximum Subarray/Substring (e.g., LeetCode 3)
```python
def find_longest_window(sequence) -> int:
    left = 0
    max_len = 0
    state = {}  # Frequency map / set / tracker

    for right in range(len(sequence)):
        # 1. Expand window: include sequence[right] into state
        add_to_state(state, sequence[right])
        
        # 2. Contract window: shrink while state violates condition
        while is_invalid(state):
            remove_from_state(state, sequence[left])
            left += 1
            
        # 3. Invariant: Window [left...right] is guaranteed VALID here
        max_len = max(max_len, right - left + 1)
        
    return max_len
```

#### Template B: Shortest / Minimum Subarray/Substring (e.g., LeetCode 209, 76)
```python
def find_shortest_window(sequence, target) -> int:
    left = 0
    min_len = float('inf')
    state = {}

    for right in range(len(sequence)):
        # 1. Expand window: include sequence[right]
        add_to_state(state, sequence[right])
        
        # 2. Contract window: shrink while condition is MET (valid)
        while is_valid(state, target):
            # Invariant: Window [left...right] is VALID here
            min_len = min(min_len, right - left + 1)
            
            # Shrink to see if a smaller valid window exists
            remove_from_state(state, sequence[left])
            left += 1
            
    return min_len if min_len != float('inf') else 0
```

---

## 3. Canonical Problem Analysis

### 3.1. LeetCode 209: Minimum Size Subarray Sum
- **Problem Statement:** Given an array of positive integers `nums` and positive integer `target`, return the minimal length of a contiguous subarray whose sum is $\ge target$.
- **Window Invariant:** During the contraction `while current_sum >= target`, the sub-slice `nums[left:right+1]` satisfies the condition.
- **State Tracker:** Scalar integer `current_sum`.
- **Complexity:** $O(N)$ Time ($L$ and $R$ each traverse at most $N$ steps), $O(1)$ Space.

```
nums = [2, 3, 1, 2, 4, 3], target = 7

R=0..3: [2, 3, 1, 2] -> sum=8 >= 7 (VALID)
        Capture min_len = 4
        Shrink L=0 (drop 2): [3, 1, 2] -> sum=6 < 7 (Break shrink loop)
R=4:    [3, 1, 2, 4] -> sum=10 >= 7 (VALID)
        Capture min_len = min(4, 4) = 4
        Shrink L=1 (drop 3): [1, 2, 4] -> sum=7 >= 7 (VALID)
        Capture min_len = min(4, 3) = 3
        Shrink L=2 (drop 1): [2, 4] -> sum=6 < 7 (Break shrink loop)
R=5:    [2, 4, 3] -> sum=9 >= 7 (VALID)
        Capture min_len = min(3, 3) = 3
        Shrink L=3 (drop 2): [4, 3] -> sum=7 >= 7 (VALID)
        Capture min_len = min(3, 2) = 2
        Shrink L=4 (drop 4): [3] -> sum=3 < 7 (Break)
Result = 2 (subarray [4, 3])
```

---

### 3.2. LeetCode 3: Longest Substring Without Repeating Characters
- **Problem Statement:** Find the length of the longest substring without duplicate characters.
- **State Tracker Options:**
  1. `seen_set` / Frequency Map with $1$-by-$1$ left-pointer advancement ($O(2N)$ operations).
  2. `last_seen_index` Map with Direct Index Skipping ($O(N)$ strict single-pass).
- **Index-Skipping Invariant:**
  $$\text{left} = \max(\text{left}, \text{last\_seen}[c] + 1)$$
  *(The `max` is mandatory to prevent the left pointer from stepping backwards into expired window ranges!)*

```python
# Direct Index-Skipping Optimization: O(N) Time, O(min(N, Sigma)) Space
def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    max_len = 0
    
    for right, char in enumerate(s):
        if char in last_seen:
            # Safeguard: Never step backward
            left = max(left, last_seen[char] + 1)
            
        last_seen[char] = right
        max_len = max(max_len, right - left + 1)
        
    return max_len
```

---

### 3.3. LeetCode 76: Minimum Window Substring
- **Problem Statement:** Given strings `s` and `t`, return minimum window substring in `s` containing all characters of `t` (including duplicate frequencies).
- **State Tracker:**
  - `target_counts = Counter(t)` (Static character requirements).
  - `window_counts = defaultdict(int)` (Active dynamic frequencies).
  - `have = 0`, `need = len(target_counts)` (Count of satisfied unique characters).
- **Match Condition:** When `window_counts[c] == target_counts[c]`, increment `have += 1`.
- **Shrink Condition:** `while have == need:` (Window is complete and valid).

```python
def min_window(s: str, t: str) -> str:
    if not s or not t or len(s) < len(t):
        return ""
        
    from collections import Counter, defaultdict
    target_counts = Counter(t)
    window_counts = defaultdict(int)
    
    have, need = 0, len(target_counts)
    min_len = float('inf')
    best_range = (0, 0)
    left = 0
    
    for right, char in enumerate(s):
        window_counts[char] += 1
        
        if char in target_counts and window_counts[char] == target_counts[char]:
            have += 1
            
        # Contract while all required characters are satisfied
        while have == need:
            # Capture optimal answer inside shrink loop
            current_len = right - left + 1
            if current_len < min_len:
                min_len = current_len
                best_range = (left, right + 1)
                
            # Remove left character
            left_char = s[left]
            window_counts[left_char] -= 1
            if left_char in target_counts and window_counts[left_char] < target_counts[left_char]:
                have -= 1
            left += 1
            
    return s[best_range[0]:best_range[1]] if min_len != float('inf') else ""
```

---

## 4. The Monotonicity Requirement & The Negative Number Trap

### 4.1. Why Negative Numbers Break Sliding Window

The sliding window algorithm relies on **Monotonicity**:
1. Incrementing $R$ strictly increases (or preserves) the window sum: $\text{Sum}(L, R+1) \ge \text{Sum}(L, R)$.
2. Incrementing $L$ strictly decreases (or preserves) the window sum: $\text{Sum}(L+1, R) \le \text{Sum}(L, R)$.

```
Positive Numbers (Monotonic):
   [2, 3, 1]  (sum = 6) ---> Expand to 4 ---> [2, 3, 1, 4]  (sum = 10, INCREASED)
   [2, 3, 1]  (sum = 6) ---> Shrink 2   ---> [3, 1]        (sum = 4, DECREASED)

Negative Numbers Present (Non-Monotonic):
   [5, 2, -8] (sum = -1) ---> Expand to 10 ---> [5, 2, -8, 10] (sum = 9, INCREASED)
   [5, -8, 4] (sum = 1)  ---> Shrink 5    ---> [-8, 4]        (sum = -4, DECREASED? NO, adding negative decreased!)
```

When negatives exist and `sum < target`, we cannot know whether to expand $R$ (hoping for positive values) or shrink $L$ (shedding negative values). **Sliding Window fails completely.**

---

### 4.2. The Fix: Prefix Sum + Hash Map ($O(N)$ Space / $O(N)$ Time)

For contiguous subarray problems with arbitrary numbers (positives, zeros, negatives), we leverage the algebraic identity:

$$\text{SubarraySum}(i \dots j) = \text{PrefixSum}[j] - \text{PrefixSum}[i-1] = K$$
$$\iff \text{PrefixSum}[i-1] = \text{PrefixSum}[j] - K$$

```python
def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    prefix_map = {0: 1}  # Base case: empty prefix sum
    current_prefix = 0
    count = 0
    
    for num in nums:
        current_prefix += num
        complement = current_prefix - k
        
        if complement in prefix_map:
            count += prefix_map[complement]
            
        prefix_map[current_prefix] = prefix_map.get(current_prefix, 0) + 1
        
    return count
```

---

## 5. Architectural & Complexity Trade-Off Matrix

| Strategy | Time Complexity | Space Complexity | Monotonicity Required? | Best Production Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Fixed-Size Window** | $O(N)$ | $O(1)$ | No | Real-time moving average telemetry, network jitter sampling. |
| **Variable Sliding Window** | $O(N)$ | $O(1)$ to $O(\Sigma)$ | **Yes** (Strictly) | Token stream parsing, TCP windowing, sub-string pattern queries. |
| **Prefix Sum + Hash Map** | $O(N)$ | $O(N)$ | **No** (Handles Negatives) | Financial transaction balancing, offset-based zero-sum accounting. |
| **Sliding Window Log (ZSET)**| $O(\log M)$ per event | $O(M)$ | No | Zero-tolerance financial API rate limiting, fraud velocity checks. |
| **Sliding Window Counter** | $O(1)$ | $O(1)$ | No | High-throughput public API edge gateways (Envoy / Cloudflare / Redis). |

---

## 6. SDE Interview Battle Card & Edge Case Checklist

- [ ] **Empty String / $N < K$:** Always include guard clause `if not s or len(s) < len(t): return ""` at top of function.
- [ ] **Result Capture Location:**
  - Finding **Maximum / Longest** $\to$ update `max_len` **AFTER / OUTSIDE** the `while invalid:` shrink loop.
  - Finding **Minimum / Shortest** $\to$ update `min_len` **INSIDE** the `while valid:` shrink loop before advancing $L$.
- [ ] **Index Pointer Regression (LC 3):** When jumping the left pointer directly using a lookup table, write `left = max(left, last_seen[char] + 1)` so the pointer never moves backwards.
- [ ] **Character Set Sizing:** In performance-critical environments (or C++/Go systems), replace dynamic hash tables with fixed-size arrays: `count = [0] * 128` (ASCII) or `count = [0] * 26` (lowercase English) for $O(1)$ cache locality.
- [ ] **Negative Values Check:** If the interview question mentions negative numbers or subtracting values, **immediately reject sliding window** and state: *"Because negative numbers break monotonicity, I will use Prefix Sum with a Hash Map."*
