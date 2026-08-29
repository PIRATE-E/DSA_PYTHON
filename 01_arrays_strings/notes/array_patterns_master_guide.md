# 🗂️ Arrays & Strings Umbrella Master Guide — SDE Interview Landscape & 30s Domain Routing

> **Primary Objective:** Within 30 seconds of reading any Arrays & Strings interview prompt, route to the correct pattern DOMAIN, know which domain wins and which is mathematically disqualified, and know each domain's solved-problem count and entry point.

---

## 🧠 1. Core Mental Paradigm

All linear array and string algorithms share a single unifying goal: eliminate $\mathcal{O}(N^2)$ brute-force nested iteration over contiguous sequences, replacing it with a single $\mathcal{O}(N)$ linear scan.

- **Contiguous Spatial Locality:**
  Arrays in Python (`list`) store elements as contiguous blocks of object references in virtual memory. Accessing any element via `nums[i]` is a single $\mathcal{O}(1)$ pointer calculation.
- **The Three Strategic Domain Philosophies:**
  1. **Two Pointers (👈👉):** Exploits sorted order or dual-ended geometry. Squeezes search boundaries or compacts data in-place without auxiliary memory.
  2. **Sliding Window (🪟):** Exploits contiguous elasticity. Advances an intake boundary `high` and contracts an eviction boundary `low` to track dynamic subsegment state.
  3. **Prefix Sum (🧮):** Exploits cumulative history. Converts range queries into instant complement lookups via hash maps, mastering negative numbers and modular arithmetic.

---

## ⚙️ 2. Domain Contrast & Operations Matrix

| Dimension / Property | 👈👉 Two Pointers | 🪟 Sliding Window | 🧮 Prefix Sum + Hash Map |
| :--- | :--- | :--- | :--- |
| **Guiding Invariant** | Inward boundary squeeze or reader-writer compaction | Contiguous window validity bounded by monotonicity | Range slice math: $P[j] - P[i-1] = K$ |
| **Pointer Topology** | Opposite ends (`low`, `high`) or Fast/Slow stride | Elastic directional window (`low` trailing `high`) | Single index sweep recording to hash map |
| **Negative Number Support**| **Yes** (if sorted or container geometry) | ❌ **Fatal:** Negatives break window monotonicity | ✅ **Native:** Handles negatives, zeros, positives |
| **Fatal Python Trap** | Scrambling indices on unsorted input with `.sort()` | Slicing strings `s[low:high]` inside loops ($\mathcal{O}(K)$ copy) | Pre-building map before loop (time-travel bug) |
| **Complexity Targets** | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ space | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ or $\mathcal{O}(|\Sigma|)$ space | $\mathcal{O}(N)$ time, $\mathcal{O}(N)$ space |
| **Core Utility** | Pairs, triplets, water containers, in-place deduplication | Subarrays/substrings with length/character constraints | Subarray sums equals $K$, parity balance, modulo divisibility |

---

## 📈 3. Cognitive Difficulty Curve (All Domains)

```text
Title: Topic 1 (Arrays & Strings) Cognitive Progression Across Domains
========================================================================================
Complexity
   ▲
   │                                                     [Domain 3: Prefix Sum]
   │                                                 Complement Hashing & 2D Grid
   │                                                    (LC #560, #974, #304)
   │                                                              ▲
   │                                                              │
   │                                [Domain 2: Sliding Window]    │
   │                              Elastic Spans & Multi-Frequency │
   │                                    (LC #3, #209, #76)        │
   │                                            ▲                 │
   │       [Domain 1: Two Pointers]             │                 │
   │     Pairs, In-Place & Triplet Sweep        │                 │
   │           (LC #167, #11, #15)              │                 │
   │                    ▲                       │                 │
   └────────────────────┴───────────────────────┴─────────────────┴─────────────────────►
                     Phase 1                 Phase 2           Phase 3
                  (Two Pointers)         (Sliding Window)   (Prefix Sum)
                   Gentle Slope              Moderate           Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Two Pointers (6 Solved 🟢):** Foundational spatial intuition. Teaches inward pointer convergence, writer-explorer in-place overwriting, and duplicate pruning.
2. **Phase 2: Sliding Window (9 Solved 🟢):** Dynamic contiguous state tracking. Progresses from static conveyor belts to elastic shrink-while-valid/invalid loops and multi-character frequency matching.
3. **Phase 3: Prefix Sum (8 Solved 🟢):** Abstract cumulative indexing. Bridges mathematics with hashing to solve problems where negative numbers break sliding window monotonicity.

---

## 🧭 4. 30-Second Unified Decision Tree

```text
Title: Topic 1 (Arrays & Strings) 30-Second Domain Routing Tree
========================================================================================
[ Problem Prompt Involving Linear Array / String / Subarray / Subsequence ]
│
├── 1. Involves PAIRS, TRIPLETS, WATER WALLS, or IN-PLACE COMPACTION?
│   └── ➔ [ROUTE: TWO POINTERS DOMAIN]
│       ├── Need pair sum in sorted array? ➔ LC #167 (Two Sum II)
│       ├── Need container area bounded by walls? ➔ LC #11 (Container Most Water)
│       ├── Need in-place deduplication / filtering? ➔ LC #26 (Remove Duplicates)
│       └── Need triplet combinations summing to 0? ➔ LC #15 (3Sum)
│       └── 📖 War Chest: notes/two_pointers.md
│
├── 2. Involves CONTIGUOUS SUBSTRING / SUBARRAY with MONOTONIC constraints (all positives)?
│   └── ➔ [ROUTE: SLIDING WINDOW DOMAIN]
│       ├── Need fixed window of size K? ➔ LC #643, LC #1423
│       ├── Need longest substring without repeats? ➔ LC #3 (Unique Substr)
│       ├── Need shortest subarray reaching sum target? ➔ LC #209 (Min Subarray Sum)
│       └── Need exact character supply vs demand? ➔ LC #76 (Min Window Substring)
│       └── 📖 War Chest: notes/sliding_window.md
│
└── 3. Involves SUBARRAY SUM EQUALS K, NEGATIVE NUMBERS, BALANCED PARITY, or MODULO?
    └── ➔ [ROUTE: PREFIX SUM DOMAIN]
        ├── Direct sum equals K with negatives? ➔ LC #560, LC #325
        ├── Equal 0s and 1s or majority domination? ➔ LC #525, LC #1124
        ├── Subarray sum divisible by K? ➔ LC #974, LC #523, LC #1590
        └── 2D rectangular submatrix query in O(1)? ➔ LC #304 (NumMatrix 2D)
        └── 📖 War Chest: notes/prefix_sum.md
========================================================================================
```

---

## ⚡ 5. Domain Routing & Disqualification Matrix

| Domain | When to USE (Trigger Keywords) | When to AVOID | Why It Fails Mathematically | Optimal Replacement |
| :--- | :--- | :--- | :--- | :--- |
| **Two Pointers** | "Sorted pair", "two sum in sorted", "contain most water", "in-place rewrite" | Unsorted array requiring original index retention | `.sort()` scrambles indices; preserving them costs $\mathcal{O}(N)$ memory | **Hash Map** (`04_hashing`) |
| **Sliding Window** | "Longest substring", "shortest subarray $\ge K$", "at most $K$ distinct", "fixed span" | Array contains negative numbers | Negatives break monotonicity: expanding can decrease sum, contracting can increase sum | **Prefix Sum + Hash Map** |
| **Prefix Sum** | "Subarray sum equals $K$", "divisible by $K$", "equal 0s/1s", "matrix region" | Looking for non-contiguous subsequences | Prefix sum difference $P[j] - P[i-1]$ strictly defines contiguous range $[i..j]$ | **Dynamic Programming / Backtracking** |

---

## 🔬 6. Python Memory Realities (Cross-Domain)

```text
Title: CPython Array Storage & Pointer Reference Architecture
========================================================================================
1. Memory Contiguity:
   Python list is a contiguous array of 8-byte pointers (PyObject*) in RAM.
   - Index lookup nums[i]: Direct memory stride offset calculation -> O(1).
   - In-place mutation nums[i] = x: Overwrites single 8-byte pointer slot -> O(1).
   - Tail append / pop: Fast amortized O(1) inside pre-allocated capacity buffer.

2. The Head Shift Penalty:
   Calling list.insert(0, x) or list.pop(0) triggers CPython's memmove(), shifting
   all N-1 memory pointers to the right or left. An N-element loop using pop(0) takes O(N^2) time.

3. Slicing Memory Multiplication:
   Writing s[low : high] allocates a completely new string/list object in memory.
   Tracking index boundaries as integers (low, high) avoids allocation churn.
========================================================================================
```

---

## 🗺️ 7. Domain Registry & Progress Map

| Domain | Tier 1 Cheat Sheet File | Archetypes | Problems Solved | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Two Pointers** | [`notes/two_pointers.md`](two_pointers.md) | 3 Archetypes | **6 Solved** (LC #167, #11, #26, #88, #15, Amazon OA) | 🟢 Completed |
| **Sliding Window** | [`notes/sliding_window.md`](sliding_window.md) | 6 Archetypes | **9 Solved** (LC #643, #1343, #1423, #209, #904, #3, #76, #424, Anchor) | 🟢 Completed |
| **Prefix Sum** | [`notes/prefix_sum.md`](prefix_sum.md) | 4 Variations | **8 Solved** (LC #560, #325, #525, #1124, #974, #523, #1590, #304) | 🟢 Completed |
| **TOTAL** | — | **13 Archetypes** | **23 Solved Problems** | **🟢 Topic 1 100%** |

---

## ⚠️ 8. Cross-Domain Ownership Boundaries

To eliminate cross-domain duplication and provide a single authoritative home for every problem:

1. **Negative Numbers Boundary:** Any problem involving subarray sums with positive AND negative numbers belongs **strictly to Prefix Sum**. Sliding window is mathematically disqualified.
2. **Subarray vs Subsequence Boundary:** Contiguous range conditions belong to **Sliding Window** or **Prefix Sum**. Non-contiguous pair or triplet matching belongs to **Two Pointers**.
3. **In-Place Write Boundary:** In-place array deduplication or merging belongs **strictly to Two Pointers** (Reader-Writer / Reverse Fill).
