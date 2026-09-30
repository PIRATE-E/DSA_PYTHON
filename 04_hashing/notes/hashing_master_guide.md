# 🗂️ Hashing Umbrella Master Guide — SDE Interview Landscape & 30s Domain Routing

> **Primary Objective:** Within 30 seconds of reading any Hashing interview prompt, route to the correct pattern DOMAIN, know which domain wins and which is mathematically disqualified, and know each domain's solved-problem count and entry point across all Topic 4 milestones.

---

## 🧠 1. Core Mental Paradigm

Sequential data structures require scanning $\mathcal{O}(N)$ items or hopping sorted branches $\mathcal{O}(\log N)$ to find an element. Hashing eliminates searching altogether by transforming data keys directly into physical memory addresses:

- **Address Transformation Paradigm:**
  A mathematical formula (**Hash Function**) maps an arbitrary key (string, integer, tuple) into a deterministic integer. A compressor (**Modulo Arithmetic** `hash(key) % capacity`) maps that integer into an exact index within a pre-allocated array of buckets in RAM, enabling direct **$\mathcal{O}(1)$ memory access**.
- **The Hotel Keycard Pigeonholes Metaphor:**
  Imagine a hotel with 10,000 rooms. A guest asks for their room key. In a linear world ($\mathcal{O}(N)$), the clerk walks down every hallway knocking on doors. In a hashing world ($\mathcal{O}(1)$), the clerk calculates a formula from the guest's name, turns around, and instantly pulls the key from pigeonhole **#42**.
- **The Pigeonhole Principle & Collision Inevitability:**
  Because the universe of possible keys is infinite but memory buckets are finite, collisions ($\text{hash}(K_1) \equiv \text{hash}(K_2) \pmod{\text{Cap}}$) are mathematically inevitable. High-performance hashing depends on how gracefully collisions are isolated and resolved.

---

## ⚙️ 2. Domain Contrast & Operations Matrix

| Dimension / Property | 🏗️ Table Design | 🎯 Complement Lookup | 📊 Frequency Bucketing | 🧩 Set Sequences |
| :--- | :--- | :--- | :--- | :--- |
| **Guiding Invariant** | Modulo bucket distribution + Collision chaining | Single-pass complement verification: `target - x in seen` | Canonical signature compression: character counts as keys | Intelligent sequence start filtering: `x - 1 not in set` |
| **Access Restriction** | Bucket list iteration | Key-value store | Multimap / grouped list | Membership testing |
| **Python Standard Tool** | Custom class / raw lists | `dict` / `{}` | `collections.defaultdict(list)` | `set` / `frozenset` |
| **Fatal Python Trap** | Linear search inside long bucket chains | Accessing missing key (`KeyError`) | Mutable key error (using `list` instead of `tuple`) | Modifying set while iterating (`RuntimeError`) |
| **Core Utility** | Underlying engine architecture | Instant pair matching | Anagram & pattern grouping | Boundary & cycle detection |
| **Complexity Target** | Average $\mathcal{O}(1)$, Worst $\mathcal{O}(N)$ | Average $\mathcal{O}(1)$ time & space | $\mathcal{O}(N \cdot K)$ time, $\mathcal{O}(N)$ space | $\mathcal{O}(N)$ time, $\mathcal{O}(N)$ space |

---

## 📈 3. Cognitive Difficulty Curve (All Domains)

```text
Title: Topic 4 (Hashing) Cognitive Progression Across Domains
========================================================================================
Complexity
   ▲
   │                                                     [Domain 4: Set Sequences]
   │                                                 Continuous Boundaries & Cycles
   │                                                       (LC #128, LC #202)
   │                                                              ▲
   │                                [Domain 3: Frequency]         │
   │                              Signatures & Anagram Buckets    │
   │                                    (LC #242, LC #49)         │
   │                                            ▲                 │
   │       [Domain 2: Complement]               │                 │
   │       Single-Pass Pair Retrieval           │                 │
   │           (LC #1, LC #454)                 │                 │
   │                   ▲                        │                 │
   │  [Domain 1: Table Design]                  │                 │
   │  Modulo Hashing & Chaining                 │                 │
   │       (LC #706, LC #705)                   │                 │
   │            ▲                               │                 │
   └────────────┴───────────────────────────────┴─────────────────┴─────────────────────►
             Phase 1                         Phase 2           Phase 3         Phase 4
          (Architecture)                  (Complement)       (Frequency)     (Sequences)
           Gentle Slope                       Gentle          Moderate          Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Table Design & Architecture (LC #706, LC #705):** Deconstructs the underlying engine. Teaches hash functions, modulo distribution, bucket arrays, and collision resolution via separate chaining.
2. **Phase 2: Complement Lookup (LC #1, LC #454):** The most fundamental SDE interview pattern. Converts an inner loop into an instant $\mathcal{O}(1)$ lookup (`seen[target - num]`).
3. **Phase 3: Frequency Bucketing & Signatures (LC #242, LC #49, LC #347):** Introduces state compression. Groups equivalent elements by mapping them to canonical immutable signatures (sorted strings or count tuples).
4. **Phase 4: Set Sequences & Coordinate Boundaries (LC #128, LC #202):** Exploits $\mathcal{O}(1)$ set membership to eliminate redundant linear scans, recognizing sequence starts via `x - 1 not in set`.

---

## 🧭 4. 30-Second Unified Decision Tree

```text
Title: Topic 4 (Hashing) 30-Second Domain Routing Tree
========================================================================================
[ Problem Prompt Involving Search Optimization, Frequencies, Pairs, or Sets ]
│
├── 1. Involves IMPLEMENTING A DICTIONARY/SET from scratch or RESOLVING COLLISIONS?
│   └── ➔ [ROUTE: HASH TABLE DESIGN DOMAIN]
│       ├── Need key-value mapping from scratch? ➔ LC #706 (Design HashMap)
│       └── Need membership set from scratch? ➔ LC #705 (Design HashSet)
│       └── 📖 War Chest: notes/hash_table_design.md
│
├── 2. Involves finding PAIRS / TUPLES summing to a target (X + Y = TARGET)?
│   └── ➔ [ROUTE: COMPLEMENT LOOKUP DOMAIN]
│       ├── Need two indices summing to target? ➔ LC #1 (Two Sum)
│       └── Need count of 4-element tuples summing to zero? ➔ LC #454 (4Sum II)
│       └── 📖 War Chest: notes/complement_lookup.md
│
├── 3. Involves COUNTING CHARACTERS, GROUPING ANAGRAMS, or FREQUENCY RANKING?
│   └── ➔ [ROUTE: FREQUENCY BUCKETING DOMAIN]
│       ├── Need validating identical letter frequencies? ➔ LC #242 (Valid Anagram)
│       ├── Need grouping strings by letter counts? ➔ LC #49 (Group Anagrams)
│       └── Need top K most frequent elements? ➔ LC #347 (Top K Frequent)
│       └── 📖 War Chest: notes/frequency_bucketing.md
│
└── 4. Involves CONTINUOUS RANGES without sorting, DEDUPLICATION, or CYCLE DETECTION?
    └── ➔ [ROUTE: SET SEQUENCES DOMAIN]
        ├── Need duplicate detection in array? ➔ LC #217 (Contains Duplicate)
        ├── Need longest consecutive integer sequence? ➔ LC #128 (Longest Consecutive)
        └── Need cycle detection in digit sum transitions? ➔ LC #202 (Happy Number)
        └── 📖 War Chest: notes/set_sequences.md
========================================================================================
```

---

## ⚡ 5. Domain Routing & Disqualification Matrix

| Domain | When to USE (Trigger Keywords) | When to AVOID | Why It Fails Mathematically | Optimal Replacement |
| :--- | :--- | :--- | :--- | :--- |
| **Table Design** | "Design hash map", "implement hash set", "without built-ins" | Standard LeetCode algorithmic questions | Implementing custom buckets adds massive boilerplate and overhead | Built-in Python `dict` / `set` |
| **Complement Lookup** | "Two sum", "pair sum equals target", "seen before" | Continuous subsegment ranges | Looking up single values cannot track cumulative subarray sums | **Prefix Sum + Hash Map** (`01_arrays_strings`) |
| **Frequency Bucketing**| "Anagram", "most frequent", "character count", "group identical" | Strict positional ordering queries | Frequency counting destroys character order and spatial coordinates | **Sliding Window / Monotonic Stack** |
| **Set Sequences** | "Longest consecutive sequence", "contains duplicate", "cycle check" | Range sum or frequency counting | Hash sets discard duplicates and count data, storing only existence | **Hash Map / Prefix Sum** |

---

## 🔬 6. Python Memory Realities (Cross-Domain)

```text
Title: CPython Compact Dict & Set Memory Architecture (Python 3.6+)
========================================================================================
1. The Compact Dict Architecture:
   CPython separates indexing from data storage to save up to 40% RAM:
   - Indices Table (Sparse array of bucket indices):
     [ -1,  0, -1,  1, -1,  2, -1, -1 ]  <-- compressed 1-byte integer offsets
   - Entries Table (Dense array preserving insertion order):
     [
       [hash_val, key_ptr, val_ptr],  <-- Entry 0
       [hash_val, key_ptr, val_ptr],  <-- Entry 1
       [hash_val, key_ptr, val_ptr]   <-- Entry 2
     ]

2. The Hashability Contract (__hash__ and __eq__):
   - To be a dictionary key or set item, an object MUST be immutable.
   - Mutable objects (list, set, dict) lack __hash__ because modifying them in-place
     would alter their bucket index, making them permanently unretrievable!
   - Tuple containing mutable items (e.g. (1, [2])) is also unhashable!

3. Load Factor & Resizing Spike:
   - When table fullness exceeds 2/3 (load factor > 0.66), CPython allocates a new
     array (double size) and re-hashes all entries.
   - Amortized O(1), but single insertion can experience a transient latency spike.
========================================================================================
```

---

## 🗺️ 7. Domain Registry & Progress Map

| Domain | Tier 1 Cheat Sheet File | Archetypes | Problems Solved | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Table Design** | [`notes/hash_table_design.md`](hash_table_design.md) | 2 Archetypes | 0 Solved (LC #706 ⏳, #705 ⏳) | 🟡 Active Phase 1 |
| **Complement Lookup** | [`notes/complement_lookup.md`](complement_lookup.md) | 2 Archetypes | 0 Solved (LC #1 ⏳, #454 ⏳) | ⬜ Planned Phase 2 |
| **Frequency Bucketing** | [`notes/frequency_bucketing.md`](frequency_bucketing.md) | 3 Archetypes | 0 Solved (LC #242 ⏳, #49 ⏳, #347 ⏳) | ⬜ Planned Phase 2 |
| **Set Sequences** | [`notes/set_sequences.md`](set_sequences.md) | 3 Archetypes | 0 Solved (LC #217 ⏳, #128 ⏳, #202 ⏳) | ⬜ Planned Phase 3 |
| **TOTAL** | — | **10 Archetypes** | **0 / 10 Solved Milestones** | **🔴 Topic 4 Starting** |

---

## ⚠️ 8. Cross-Domain Ownership Boundaries

To eliminate cross-domain duplicate claims and preserve single-source authority:

1. **Subarray Sum Equals K (LC #560):**
   - **Authoritative Owner:** **Topic 1 (Prefix Sum Domain)**.
   - **Rationale:** While it uses a hash map for lookup, the fundamental algorithmic breakthrough is prefix sum difference math ($S[j] - S[i] = K$).
2. **LRU / LFU Cache (LC #146, LC #460):**
   - **Authoritative Owner:** **Topic 2 (Composite Cache Domain)**.
   - **Rationale:** Requires bidirectional doubly-linked pointer rewiring coordinated with a hash map.
3. **Two Sum II — Sorted Array (LC #167):**
   - **Authoritative Owner:** **Topic 1 (Two Pointers Domain)**.
   - **Rationale:** Because the array is sorted, the inward two-pointer approach achieves $\mathcal{O}(1)$ space, strictly dominating hashing's $\mathcal{O}(N)$ memory.
