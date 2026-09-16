# 🗂️ Linked Lists Umbrella Master Guide — SDE Interview Landscape & 30s Domain Routing

> **Primary Objective:** Within 30 seconds of reading any Linked List interview prompt, route to the correct pattern DOMAIN, identify pointer custody and sentinel requirements, and determine the optimal entry point across all 15 solved milestones.

---

## 🧠 1. Core Mental Paradigm

Linked List algorithms operate in a fundamentally different memory world than contiguous arrays: elements do not live in contiguous RAM blocks, and random indexing $\mathcal{O}(1)$ is physically impossible.

- **Pointer Custody (Rebinding vs Mutation):**
  - **Rebinding a pointer variable (`curr = nxt`):** Merely moves your finger to point at a different node in heap memory. It changes zero node data.
  - **Mutating a node attribute (`curr.next = prev`):** Alters the physical wire connecting two heap nodes in RAM. If you mutate a `.next` wire before caching where it originally led, the entire downstream list is orphaned and destroyed by Python's garbage collector.
- **The Toy Train Coupling Metaphor:**
  Imagine freight train cars connected by mechanical couplers. You cannot teleport to car #5; you must walk through couplers #1, #2, #3, and #4. To splice in a new car or invert a train's direction, you must hold the uncoupled segment in your hands before snapping in the new couplers.
- **Deep Reference Model:**
  For full CPython object header layout, `PyObject*` addresses, and pointer visual diagrams, see [`notes/singly_linked_list/00_python_pointers_and_memory_model.md`](singly_linked_list/00_python_pointers_and_memory_model.md).

---

## ⚙️ 2. Domain Contrast & Operations Matrix

| Domain | Pointer Topology | Sentinel Dummy Needed? | Fatal Python Trap | Complexity Target | Core Utility |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sentinel Rewiring** | Singly forward (`next`) | **Mandatory** (`dummy = ListNode(0, head)`) | Losing head reference when original head is removed | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ space | Insertion, deletion, element filtering, zipper merging |
| **In-Place Reversal** | Singly forward (`next`) | **Mandatory for subsegments** (Guards $L=1$) | Overwriting `curr.next` before caching `curr.next` | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ space | Whole list inversion, subsegment $[L, R]$ leapfrog reversal |
| **Fast & Slow Pointers** | Singly dual-speed | Optional (Mandatory for Caliper Gap LC #19) | Step-0 suffocation (`while fast != slow:` before stepping) | $\mathcal{O}(N)$ time, $\mathcal{O}(1)$ space | Midpoints, cycle detection, cycle entrance, caliper distance |
| **Composite Cache** | Doubly bidirectional (`prev`, `next`) | **Mandatory** (Twin Head & Tail Sentinels) | Breaking bidirectional wire sync (`prev.next != next.prev`) | $\mathcal{O}(1)$ ops, $\mathcal{O}(\text{Cap})$ space | LRU/LFU cache, browser history, multi-level flattening |

---

## 📈 3. Cognitive Difficulty Curve (All Domains)

```text
Title: Topic 2 (Linked Lists) Cognitive Progression Across Domains
========================================================================================
Complexity
   ▲
   │                                                     [Domain 4: Composite Cache]
   │                                                 Doubly Linked List + Hash Map
   │                                                      (LC #146, LC #460)
   │                                                              ▲
   │                                [Domain 3: Fast & Slow]       │
   │                              Caliper Gap & Cycle Entrance    │
   │                                    (LC #19, LC #142)         │
   │                                            ▲                 │
   │       [Domain 2: In-Place Reversal]        │                 │
   │       3-Wire Splice & Leapfrog Inversion   │                 │
   │               (LC #206, LC #92)            │                 │
   │                    ▲                       │                 │
   │  [Domain 1: Sentinel Rewiring]             │                 │
   │  Dummy Boundary & Zipper Merge             │                 │
   │       (LC #707, LC #203, LC #21)           │                 │
   │            ▲                               │                 │
   └────────────┴───────────────────────────────┴─────────────────┴─────────────────────►
             Phase 1                         Phase 2           Phase 3         Phase 4
           (Sentinel)                       (Reversal)       (Two-Pointer)   (Composite)
          Gentle Slope                       Moderate            Steep          Boss
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Sentinel Rewiring (3 Solved 🟢):** Basic node mechanics. Eliminates edge-case null checks at list boundaries using `dummy = ListNode(0, head)`.
2. **Phase 2: In-Place Reversal (2 Solved 🟢):** Temporal pointer discipline. Teaches in-place arrow flipping without node allocations, progressing from whole list to subsegments.
3. **Phase 3: Fast & Slow Pointers (6 Solved 🟢):** Multi-pointer relative coordinate math. Solves midpoint detection, cycle detection, cycle entrance ($L_1 = C - L_2$), and composite palindromes.
4. **Phase 4: Doubly & Composite Cache (4 Solved 🟢):** Systems architecture. Integrates doubly linked lists with hash maps to achieve strict $\mathcal{O}(1)$ eviction.

---

## 🧭 4. 30-Second Unified Decision Tree

```text
Title: Topic 2 (Linked Lists) 30-Second Domain Routing Tree
========================================================================================
[ Problem Prompt Involving Linked List Nodes / Pointers / Cache Structures ]
│
├── 1. Involves INSERTION, DELETION, FILTERING, or MERGING sorted lists?
│   └── ➔ [ROUTE: SENTINEL REWIRING DOMAIN]
│       ├── Need basic design or node manipulation? ➔ LC #707 (Design Linked List)
│       ├── Need removing target value nodes? ➔ LC #203 (Remove Elements)
│       └── Need combining two sorted lists? ➔ LC #21 (Merge Two Sorted Lists)
│       └── 📖 War Chest: notes/sentinel_rewiring.md
│
├── 2. Involves INVERTING POINTER DIRECTIONS in-place without auxiliary nodes?
│   └── ➔ [ROUTE: IN-PLACE REVERSAL DOMAIN]
│       ├── Need reversing entire list? ➔ LC #206 (Reverse Linked List)
│       ├── Need reversing subsegment [L, R]? ➔ LC #92 (Reverse Linked List II)
│       └── Need reversing in groups of K? ➔ LC #25 (⏳ Deferred)
│       └── 📖 War Chest: notes/in_place_reversal.md
│
├── 3. Involves MIDPOINT, CYCLE DETECTION, CALIPER DISTANCE, or SYMMETRY?
│   └── ➔ [ROUTE: FAST & SLOW POINTERS DOMAIN]
│       ├── Need N-th node from end of list? ➔ LC #19 (Fixed Caliper Gap)
│       ├── Need middle node of list? ➔ LC #876 (Middle of Linked List)
│       ├── Need checking if cycle exists? ➔ LC #141 (Floyd's Cycle)
│       ├── Need exact cycle entrance node? ➔ LC #142 (Cycle Entrance Law)
│       └── Need palindrome check or reorder? ➔ LC #234, LC #143 (Composite Mid+Rev)
│       └── 📖 War Chest: notes/fast_slow_pointers.md
│
└── 4. Involves BIDIRECTIONAL STEPPING, TREE FLATTENING, or O(1) EVICTION CACHE?
    └── ➔ [ROUTE: COMPOSITE CACHE DOMAIN]
        ├── Need forward/backward browser navigation? ➔ LC #1472 (Browser History)
        ├── Need flattening multi-level child branches? ➔ LC #430 (Flatten Multilevel)
        ├── Need O(1) Least Recently Used cache? ➔ LC #146 (LRU Cache)
        └── Need O(1) Least Frequently Used cache? ➔ LC #460 (LFU Cache)
        └── 📖 War Chest: notes/composite_cache.md
========================================================================================
```

---

## ⚡ 5. Domain Routing & Disqualification Matrix

| Domain | When to USE (Trigger Keywords) | When to AVOID | Why It Fails Mathematically | Optimal Replacement |
| :--- | :--- | :--- | :--- | :--- |
| **Sentinel Rewiring** | "Remove elements", "merge sorted lists", "insert node" | Reversing pointer orientations | Traversal rewiring only shifts forward pointers, cannot invert direction | **In-Place Reversal** |
| **In-Place Reversal** | "Reverse list", "reverse subsegment between left and right" | Cyclic structures or search queries | Reversing a list with a cycle creates an infinite pointer loop | **Fast & Slow Pointers** |
| **Fast & Slow** | "Cycle detection", "middle node", "nth from end", "palindrome" | Random index lookup $O(1)$ | Linked nodes require linear pointer hopping; random access is $\mathcal{O}(N)$ | **Array / Hash Map** |
| **Composite Cache** | "LRU cache", "LFU cache", "browser history", "O(1) get and put" | Memory-constrained embedded chips | Doubly linked nodes carry 3 pointer references (`prev`, `next`, `val`), high memory overhead | **Circular Ring Buffer** |

---

## 🔬 6. Python Memory Realities (Cross-Domain)

```text
Title: CPython Node Allocation & Pointer Reference Architecture
========================================================================================
1. Dispersed Heap Allocation:
   Each ListNode instance is a full Python heap object (~48 to 56 bytes) containing
   ob_refcnt, ob_type, and __dict__ pointers. Nodes are scattered arbitrarily across
   virtual address space, causing CPU L1/L2 cache misses on every pointer hop (node = node.next).

2. Object Identity vs Value Equality:
   - fast == slow: Invokes Python __eq__ operator (may compare values or fall back to id).
   - fast is slow: Directly compares memory addresses (PyObject* pointers) in CPU registers.
   In cycle detection and node tracking, ALWAYS compare object identity: if fast is slow.

3. Cyclic Reference Memory Leak:
   If a linked list contains a cycle (node.next = head), reference count never drops to 0!
   Python relies on cyclic garbage collector (gc generation sweeps) to reclaim memory.
========================================================================================
```

---

## 🗺️ 7. Domain Registry & Progress Map

| Domain | Tier 1 Cheat Sheet File | Archetypes | Problems Solved | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Sentinel Rewiring** | [`notes/sentinel_rewiring.md`](sentinel_rewiring.md) | 2 Archetypes | **3 Solved** (LC #707, #203, #21) | 🟢 Completed |
| **In-Place Reversal** | [`notes/in_place_reversal.md`](in_place_reversal.md) | 2 Archetypes | **2 Solved** (LC #206, #92; LC #25 ⏳) | 🟢 Completed |
| **Fast & Slow Pointers** | [`notes/fast_slow_pointers.md`](fast_slow_pointers.md) | 4 Archetypes | **6 Solved** (LC #19, #876, #141, #142, #234, #143) | 🟢 Completed |
| **Composite Cache** | [`notes/composite_cache.md`](composite_cache.md) | 4 Archetypes | **4 Solved** (LC #1472, #430, #146, #460) | 🟢 Completed |
| **TOTAL** | — | **12 Archetypes** | **15 Solved Problems** | **🟢 Topic 2 100%** |

---

## ⚠️ 8. Cross-Domain Ownership Boundaries

To eliminate cross-domain confusion and provide a single authoritative home for every problem:

1. **Fixed Caliper Gap Boundary (LC #19):** Owned **strictly by Fast & Slow Pointers Domain** because it relies on launching two pointers with a fixed coordinate gap ($N$ steps).
2. **Composite Inversion Boundary (LC #234, LC #143):** These composite problems require both Fast & Slow (for mid finding) AND In-Place Reversal (for second half). They are **owned by Fast & Slow Pointers**, cross-linking to In-Place Reversal for the reversal step.
3. **Composite Cache Boundary (LC #146, LC #460):** Doubly linked list integrated with hash maps is owned **strictly by Composite Cache Domain**.
