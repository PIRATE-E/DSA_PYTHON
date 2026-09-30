# 🥞 Next Greater Element I (LeetCode #496) — Archetype 3A: Subset Query Mapping

> **Problem Focus:** Given two arrays `nums1` and `nums2` where `nums1` is a subset of `nums2`, find the next greater element in `nums2` for every element of `nums1`. If none exists, return `-1`.  
> **Difficulty:** Easy | **Complexity Target:** $O(N + M)$ Time, $O(N)$ Space  
> **Official LeetCode Benchmark:** 🟢 Accepted

---

## 📺 Recommended Learning Video Sources

- 🎥 **NeetCode:** [Next Greater Element I - Monotonic Stack - Leetcode 496 - Python](https://www.youtube.com/watch?v=KLlXCFG5TnA) — Clean explanation of fusing a monotonic decreasing stack with a hash map to answer subset queries in $O(1)$ time.
- 🎥 **take U forward (Striver):** [Next Greater Element Series](https://takeuforward.org/) — Structural derivation of precomputation using monotonic stacks.

---

## 🌍 Real-World Production Hook & Physical Metaphor

- **Real-World Hook (Database Secondary Indexing & Cache Materialization):** In database systems, querying sub-collections of items repeatedly against an un-indexed table leads to expensive full table scans ($O(M \times N)$). Production systems solve this by precomputing relationships in a single background pass and storing them in an in-memory hash table (materialized index), allowing subsequent queries to resolve in $O(1)$ constant time.
- **Physical Metaphor (The Lost & Found Bulletin Board):** Imagine $M$ people looking for their lost bags in a giant warehouse of $N$ items. If every person walks through the entire warehouse one by one, total time is $M \times N$. Instead, the warehouse manager does a single walk-through, records the location of every item on a central bulletin board (`hash_map`), and each person simply reads the board instantly in $O(1)$ time.

---

## 🔑 Core Theory & Mathematical Derivation

### 1. The Waste in Brute Force ($O(M \times N)$)
A naive approach takes each element $x \in \text{nums1}$, locates $x$ in `nums2`, and scans rightward in `nums2` until finding a greater element:
$$\text{Time} = O(M \times N)$$
For $M, N = 1000$, this performs up to $10^6$ operations. While it passes on small limits, it fails to scale to production workloads.

### 2. The Two-Phase Precomputation Invariant ($O(N + M)$)
We decouple the problem into two distinct linear steps:
1. **Phase 1 (Precomputation on `nums2` in $O(N)$ Time):**
   Use a **Monotonic Decreasing Stack** over `nums2` to find the next greater element for *every* number in `nums2`. Record the mapping in a hash map:
   $$\text{next\_greater\_map}[x] = \text{first element to the right of } x \text{ strictly greater than } x$$
2. **Phase 2 (Instant Lookup for `nums1` in $O(M)$ Time):**
   Iterate through `nums1` and retrieve each precomputed result in $O(1)$ time using dictionary lookup:
   $$\text{result}[i] = \text{next\_greater\_map.get}(\text{nums1}[i], -1)$$

### 3. Values on Stack vs Indices on Stack
In **LeetCode #739 (Daily Temperatures)**, we stored **indices** because we needed to compute the distance (`curr_inx - smaller_inx`).
In **LeetCode #496**:
- All elements in `nums2` are strictly **unique**.
- We only need the **actual value**, not the index distance.
- Therefore, the monotonic stack can store the **values directly**: `stack = []`.

---

## 👁️ Visual Model & ASCII State Trace

### Complete Trace for: `nums1 = [4, 1, 2]`, `nums2 = [1, 3, 4, 2]`

```text
Phase 1: Scan nums2 = [1, 3, 4, 2] with Monotonic Decreasing Stack

num | Stack Before Eviction | Eviction (num > stack[-1]) | Map Mutation (map[smaller] = num) | Stack After Push
-----------------------------------------------------------------------------------------------------------------
 1  | [ ]                   | None                       | None                              | [ 1 ]
 3  | [ 1 ]                 | 3 > 1 ➔ Pop 1              | map[1] = 3                        | [ 3 ]
 4  | [ 3 ]                 | 4 > 3 ➔ Pop 3              | map[3] = 4                        | [ 4 ]
 2  | [ 4 ]                 | 2 < 4 ➔ None               | None                              | [ 4, 2 ]
-----------------------------------------------------------------------------------------------------------------
End of nums2 scan: Stack contains [4, 2] (No greater element exists for 4 or 2).
Precomputed Map: {1: 3, 3: 4}

Phase 2: Instant O(1) Lookup for nums1 = [4, 1, 2]

query | map.get(query, -1) | Output
------------------------------------
  4   | -1 (not in map)   | -1
  1   | 3                 |  3
  2   | -1 (not in map)   | -1
------------------------------------
Final Result: [-1, 3, -1]
```

---

## ⚡ Complexity Analysis

- **Time Complexity:** $O(N + M)$ linear time, where $N = \text{len(nums2)}$ and $M = \text{len(nums1)}$.
  - Phase 1 pushes and pops each of the $N$ elements at most once: $O(N)$.
  - Phase 2 performs $M$ constant-time hash map queries: $O(M)$.
- **Space Complexity:** $O(N)$ auxiliary space for the hash map and stack holding at most $N$ elements.

---

## ⚠️ The Learner Pitfall Archive

### 1. The Inverted Map Role Trap
- **Trap:** Mapping `next_greater_val -> smaller_val` instead of `smaller_val -> next_greater_val`.
- **Consequence:** You query the map with a number from `nums1` looking for its next greater element, but the key doesn't match the query value.
- **Rule:** The key is the **searcher** (`smaller_val`); the value is the **resolver** (`num`).

### 2. Redundant Indices vs Direct Value Stacking
- **Trap:** Storing indices in the stack and doing `nums2[stack[-1]]` when indices are never requested by the problem.
- **Rule:** When all elements are unique and the answer requires the value itself, store values directly on the stack to keep the code concise and clean.

### 3. Missing Elements Fallback
- **Trap:** Forgetting that numbers left on the stack after scanning `nums2` never find a greater element.
- **Rule:** Use `dict.get(x, -1)` during Phase 2 to automatically assign `-1` to any value without an eviction entry.

### 4. The `dict.fromkeys(nums2, -1)` Default Initialization Advantage
- **Insight:** Pre-seeding the hash map upfront with default `-1` values (`dict.fromkeys(nums2, -1)`) ensures that all keys in `nums2` are guaranteed to exist in the map.
- **Advantage:** Eliminates the need for safe dictionary access (`.get()`) or a post-loop cleanup pass over the un-evicted stack elements. Direct dictionary lookup `num_map[val]` is guaranteed to succeed in $O(1)$ time.

### 5. In-Place Mutation vs Immutability Trade-Off
- **Insight:** Overwriting `nums1` in-place (`nums1[inx] = num_map[val]`) eliminates allocating an extra list of size $M$.
- **Production Note:** While optimal in competitive programming and interview benchmarks for zero-allocation memory scores, be aware that in production libraries, mutating input arguments can cause side effects for callers. If data immutability is required, list comprehension `[num_map[x] for x in nums1]` creates a clean independent copy.
