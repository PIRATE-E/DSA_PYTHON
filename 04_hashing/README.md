# 🔑 Topic 4 — Hashing

> ⏸️ **Strategic Deferral Notice (2026-10-01):**  
> Core hash table engine mechanics have been mastered and verified in [LeetCode #706 (Design HashMap)](code/hash_table_design/01_lc706_design_hashmap.py) 🟢 Accepted. To achieve the Q4 2026 roadmap target of completing Topics 5, 6, and 7 (Trees, Heaps, Graphs) before year-end, subsequent high-level application domains are **temporarily paused**. Python's native `dict` and `set` serve as trusted $\mathcal{O}(1)$ primitives during Tree and Graph traversals.

## 🌍 Real-World Hook

> "Every time you use a Python `dict` or `set`, you are using a hash table. It transforms arbitrary keys into physical memory addresses via deterministic hashing and modulo arithmetic, delivering average $\mathcal{O}(1)$ lookup, insertion, and deletion instead of scanning every item."

- **In-Memory Caches (Redis, Memcached):** Key-value lookup in $\mathcal{O}(1)$ supporting millions of queries per second.
- **DNS Resolution:** Mapping domain names (`google.com`) directly to IP addresses.
- **Database Query Indexing:** Hash indexes enabling constant-time row retrieval by primary key.
- **Deduplication & Anomaly Detection:** Real-time stream filtering for fraud and duplicate event rejection.

---

## 🎯 Learning Objectives

- [x] Understand hash functions, determinism, uniform distribution, and prime modulo compression.
- [x] Implement a full Hash Table from scratch with Separate Chaining collision handling ([LC #706](code/hash_table_design/01_lc706_design_hashmap.py)).
- [ ] Implement a full Hash Set with Separate Chaining collision handling (LC #705).
- [ ] Master the Single-Pass Complement Lookup pattern and the Universal Target Matrix (LC #1, LC #454).
- [ ] Group anagrams using canonical 26-integer count tuples and sort frequencies in $\mathcal{O}(N)$ using reverse bucket arrays (LC #242, LC #49, LC #347).
- [ ] Detect state-space cycles and extract continuous streaks using intelligent left-boundary filtering (`x - 1 not in set`) (LC #217, LC #128, LC #202).

> **Master Umbrella Cheat Sheet:** [`notes/hashing_master_guide.md`](notes/hashing_master_guide.md)  
> Hashing eliminates sequential search loops by mapping arbitrary keys directly to RAM addresses across 4 foundational pattern domains.

---

## 📈 Cognitive Difficulty & Pedagogical Progression

Topic 4 sequences problems across 4 distinct domains—from underlying engine mechanics to advanced sequence boundary isolation:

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

| Domain | Focus & Mental Model | Status | War Chest Cheat Sheet | Dedicated Notes Folder |
| :--- | :--- | :--- | :--- | :--- |
| **Domain 1: Table Design** | Modulo distribution, separate chaining buckets | 🟡 Active Phase 1 (1/2 Solved) | [`notes/hash_table_design.md`](notes/hash_table_design.md) | [`notes/hash_table_design/`](notes/hash_table_design/README.md) |
| **Domain 2: Complement Lookup** | Single-pass pair matching, tuple meet-in-middle | ⬜ Planned Phase 2 | [`notes/complement_lookup.md`](notes/complement_lookup.md) | [`notes/complement_lookup/`](notes/complement_lookup/README.md) |
| **Domain 3: Frequency Bucketing**| Character count tuples, reverse frequency arrays | ⬜ Planned Phase 2 | [`notes/frequency_bucketing.md`](notes/frequency_bucketing.md) | [`notes/frequency_bucketing/`](notes/frequency_bucketing/README.md) |
| **Domain 4: Set Sequences** | True streak head filtering (`x - 1`), state cycles | ⬜ Planned Phase 3 | [`notes/set_sequences.md`](notes/set_sequences.md) | [`notes/set_sequences/`](notes/set_sequences/README.md) |

---

## 🏆 Problem Catalog

| # | Problem | LeetCode ID | Difficulty | Domain | Status | Code Starter File (planned) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Design HashMap** | LC #706 | Easy | Table Design | 🟢 Accepted | [`code/hash_table_design/01_lc706_design_hashmap.py`](code/hash_table_design/01_lc706_design_hashmap.py) |
| **02** | **Design HashSet** | LC #705 | Easy | Table Design | ⏳ Planned | `code/hash_table_design/02_lc705_design_hashset.py` |
| **03** | **Two Sum** | LC #1 | Easy | Complement | ⏳ Planned | `code/complement_lookup/03_lc1_two_sum.py` |
| **04** | **4Sum II** | LC #454 | Medium | Complement | ⏳ Planned | `code/complement_lookup/04_lc454_4sum_ii.py` |
| **05** | **Valid Anagram** | LC #242 | Easy | Frequency | ⏳ Planned | `code/frequency_bucketing/05_lc242_valid_anagram.py` |
| **06** | **Group Anagrams** | LC #49 | Medium | Frequency | ⏳ Planned | `code/frequency_bucketing/06_lc49_group_anagrams.py` |
| **07** | **Top K Frequent Elements** | LC #347 | Medium | Frequency | ⏳ Planned | `code/frequency_bucketing/07_lc347_top_k_frequent_elements.py` |
| **08** | **Contains Duplicate** | LC #217 | Easy | Set Sequences | ⏳ Planned | `code/set_sequences/08_lc217_contains_duplicate.py` |
| **09** | **Happy Number** | LC #202 | Easy | Set Sequences | ⏳ Planned | `code/set_sequences/09_lc202_happy_number.py` |
| **10** | **Longest Consecutive Sequence** | LC #128 | Medium | Set Sequences | ⏳ Planned | `code/set_sequences/10_lc128_longest_consecutive_sequence.py` |

> ⚠️ **Link Honesty Note:** Starter files are scaffolded per problem (AGENTS.md §8) only when each problem enters its learning phase. The paths above are **planned locations** — `0 / 10` exist yet. Links activate as problems begin.

---

## 📂 Granular Directory Architecture

```text
04_hashing/
├── code/                              # 🟢 1/10 problems solved
│   ├── hash_table_design/             # 01_lc706 (Accepted), 02_lc705 (planned)
│   ├── complement_lookup/             # planned: 03_lc1, 04_lc454
│   ├── frequency_bucketing/           # planned: 05_lc242, 06_lc49, 07_lc347
│   └── set_sequences/                 # planned: 08_lc217, 09_lc202, 10_lc128
├── notes/
│   ├── hashing_master_guide.md        # Tier 0 Master Umbrella Guide (U1–U8)
│   ├── hash_table_design.md           # Tier 1 War Chest (Domain 1)
│   ├── hash_table_design/             # Domain 1 Subfolder
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_hash_functions_and_modulo.md
│   │   └── 02_separate_chaining_collision.md
│   ├── complement_lookup.md           # Tier 1 War Chest (Domain 2)
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_two_sum_complement.md
│   │   └── 02_tuple_splitting_meet_in_middle.md
│   ├── frequency_bucketing.md         # Tier 1 War Chest (Domain 3)
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_character_frequency_signatures.md
│   │   └── 02_reverse_bucket_frequency_sort.md
│   └── set_sequences.md               # Tier 1 War Chest (Domain 4)
│       ├── README.md                  # Navigation Index & Taxonomy
│       ├── 01_membership_deduplication.md
│       ├── 02_longest_consecutive_boundaries.md
│       └── 03_state_cycle_detection.md
└── README.md                          # Master Topic 4 Index & Dashboard
```
