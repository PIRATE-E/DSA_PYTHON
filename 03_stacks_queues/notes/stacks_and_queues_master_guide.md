# 🗂️ Stacks & Queues Umbrella Master Guide — SDE Interview Landscape & 30s Domain Routing

> **Primary Objective:** Within 30 seconds of reading any Stack or Queue interview prompt, route to the correct pattern DOMAIN, know which domain wins and which is mathematically disqualified, and know each domain's solved-problem count and entry point across all 19 solved milestones.

---

## 🧠 1. Core Mental Paradigm

Linear sequence problems demand either immediate backward recency or forward-moving fairness:

- **The Universal Dichotomy:**
  - **Stacks prioritize RECENCY (LIFO):** The most recent element pushed is the first to be inspected or removed. Models nested hierarchies, syntax scopes, undo histories, and nearest monotonic boundaries.
  - **Queues prioritize FAIRNESS & ORDER (FIFO):** The oldest element enqueued is the first to be processed. Models arrival order, moving time windows, buffer stability, and level-by-level breadth exploration.
- **Physical Metaphors:**
  - **Stack (Cafeteria Plate Dispenser):** Spring-loaded plates can only be added to or taken from the top. Inspecting or grabbing a plate from the bottom breaks the mechanism.
  - **Queue (Bank Teller Velvet Rope Line):** Customers join at the tail of the line and exit from the front counter. Cutting in or serving out of order violates fairness.
- **Deep Reference Models:**
  - Stack War Chest: [`stacks/stack_patterns_master_guide.md`](stacks/stack_patterns_master_guide.md)
  - Queue War Chest: [`queues/queue_patterns_master_guide.md`](queues/queue_patterns_master_guide.md)
  - Deciding Factor Guide: [`monotonic_stack_vs_queue.md`](monotonic_stack_vs_queue.md) (Stack vs Deque Disqualification Analysis)

---

## ⚙️ 2. Domain Contrast & Operations Matrix

| Dimension / Property | 🥞 Stack (LIFO) | 🗄️ Queue (FIFO) |
| :--- | :--- | :--- |
| **Guiding Invariant** | **Last-In, First-Out (LIFO)**<br>Latest arrival is served first | **First-In, First-Out (FIFO)**<br>Oldest arrival is served first |
| **Access Symmetry** | **Single-Ended** (Top ONLY)<br>Push and Pop occur at the exact same end | **Double-Ended** (Rear in, Front out)<br>Insert at Tail, Remove from Head |
| **Python Standard Tool** | Standard `list`<br>(`append()` and `pop()`) | `collections.deque`<br>(`append()` and `popleft()`) |
| **Fatal Python Trap** | Unchecked empty stack pop (`IndexError`) | **`list.pop(0)`** $\to$ $\mathcal{O}(N)$ contiguous memory shift disaster! |
| **Core Mental Paradigm** | **Recency, Reversal, Backtracking**<br>Undo stack, Call stack, AST syntax parsing | **Fairness, Streaming, Moving Buffers**<br>Message brokers, Rate limiters, Sliding windows |
| **Specialized Variant** | **Monotonic Stack** (Linear extrema scanning) | **Monotonic Deque** (Sliding window extrema) |
| **Complexity Target** | Push: $\mathcal{O}(1)$, Pop: $\mathcal{O}(1)$, Top: $\mathcal{O}(1)$ | Enqueue: $\mathcal{O}(1)$, Dequeue: $\mathcal{O}(1)$, Front: $\mathcal{O}(1)$ |

---

## 📈 3. Cognitive Difficulty Curve (All Domains)

```text
Title: Topic 3 (Stacks & Queues) Cognitive Progression Across Domains
========================================================================================
Complexity
   ▲
   │                                              [Archetype 3]          [Archetype 7]
   │                                             Monotonic Stack        Monotonic Deque
   │                                            (LC #84, LC #42)           (LC #239)
   │                                                    ▲                      ▲
   │                                                    │                      │
   │                                [Archetype 2]       │        [Archetype 5] │
   │                               Expression Parser    │       Circular Buffer│
   │                               (LC #150, LC #394)   │          (LC #622)   │
   │                                       ▲            │              ▲       │
   │       [Archetype 1]                   │            │              │       │
   │      LIFO Reductions                  │            │[Archetype 6] │       │
   │     (LC #20, LC #1047)                │            │Stream Queue  │       │
   │             ▲                         │            │(LC #933, BFS)│       │
   └─────────────┴─────────────────────────┴────────────┴──────────────┴───────┴───────►
             PILLAR 1: STACKS (14 Solved 🟢)                 PILLAR 2: QUEUES (5 Solved 🟢)
             Gentle ───► Moderate ───► Steep ───► Boss       Gentle ───► Moderate ──► Boss
========================================================================================
```

### Strategic Progression Rationale:
1. **Stack Pillar — Phase 1 to 4 (14 Solved 🟢):** Delimiter Matching (LC #20, #921, #1249) $\to$ Reductions (LC #1047, #71) $\to$ State Invariants (LC #155, #232) $\to$ Expression Parsers (LC #150, #394) $\to$ Monotonic Stack Titans (LC #739, #503, #496, #84, #42).
2. **Queue Pillar — Phase 5 to 8 (5 Solved 🟢):** Ring Buffer Hardware Memory (LC #622, #641) $\to$ Stream Rate Limiting (LC #933) $\to$ Monotonic Deque Window Titan (LC #239) $\to$ Queue Simulation (LC #225).

---

## 🧭 4. 30-Second Unified Decision Tree

```text
Title: Topic 3 (Stacks & Queues) 30-Second Domain Routing Tree
========================================================================================
[ Problem Prompt Involving Linear Sequences / Strings / Streams / Moving Windows ]
│
├── 1. Involves RECENCY, NESTED CONTEXT, RETROSPECTIVE MATCHING, or MONOTONIC BOUNDARIES?
│   └── ➔ [ROUTE: STACK PILLAR]
│       ├── Need symmetrical delimiter matching or adjacent reduction? ➔ Archetype 1 (LC #20, #1047)
│       ├── Need operator evaluation or nested string decoding? ➔ Archetype 2 (LC #150, #394)
│       ├── Need nearest greater/smaller element or bounding area? ➔ Archetype 3 (LC #739, #84, #42)
│       └── Need O(1) minimum tracking or queue simulation? ➔ Archetype 4 (LC #155, #232)
│       └── 📖 War Chest: stacks/stack_patterns_master_guide.md
│
└── 2. Involves FAIRNESS, ARRIVAL TIMESTAMPS, FIXED-CAPACITY BUFFERS, or WINDOW EXTREMA?
    └── ➔ [ROUTE: QUEUE PILLAR]
        ├── Need fixed-capacity memory buffer with zero reallocation? ➔ Archetype 5 (LC #622, #641)
        ├── Need time-window expiration or stream rate limiting? ➔ Archetype 6 (LC #933)
        ├── Need maximum/minimum inside a moving sliding window? ➔ Archetype 7 (LC #239)
        └── Need simulating stack behavior using queue primitives? ➔ Archetype 8 (LC #225)
        └── 📖 War Chest: queues/queue_patterns_master_guide.md
========================================================================================
```

---

## ⚡ 5. Domain Routing & Disqualification Matrix

| Domain | When to USE (Trigger Keywords) | When to AVOID | Why It Fails Mathematically | Optimal Replacement |
| :--- | :--- | :--- | :--- | :--- |
| **Stack Pillar** | "Valid brackets", "adjacent duplicates", "evaluate expression", "next greater", "histogram area", "trap water" | Sliding time windows, arrival fairness, breadth-first search | LIFO reverses order of arrival; single stack cannot access oldest elements without popping all newer items | **Queue Pillar** (`collections.deque`) |
| **Queue Pillar** | "Fixed buffer", "recent calls within $T$", "sliding window maximum", "first-come first-served", "BFS level order" | Nested syntax parsing, backward cancellation, nearest monotonic neighbor | FIFO evacuates the oldest element first, losing access to immediately previous nested context or local monotonic neighbor | **Stack Pillar** (`list`) |

---

## 🔬 6. Python Memory Realities (Cross-Domain)

```text
Title: CPython Memory Architecture: list vs collections.deque vs Ring Buffer
========================================================================================
1. Python list (Contiguous Dynamic Array for Stacks):
   - append(x): O(1) amortized
   - pop():     O(1) from the top/end
   - pop(0):    O(N) DISASTER! Shifts all N-1 pointers in RAM via memmove().
                Repeated pop(0) in a loop turns an O(N) algorithm into O(N^2) TLE.

2. collections.deque (Doubly-Linked 64-Element Chunk Array for Queues):
   - append(x):    O(1) strict
   - pop():        O(1) strict
   - popleft():    O(1) FAST! Merely advances internal block index pointer.
   - q[i]:         O(N) SLOW! Requires traversing linked block nodes. Use only ends!

3. Circular Ring Buffer (Pre-allocated Array of size K):
   - enQueue(x): O(1) strict. Overwrites index via modulo arithmetic.
   - deQueue():  O(1) strict. Advances head pointer via modulo arithmetic.
   - Memory:     O(K) constant allocation. Zero garbage collection churn.
========================================================================================
```

---

## 🗺️ 7. Domain Registry & Progress Map

| Domain | Tier 1 Cheat Sheet File | Archetypes | Problems Solved | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Stack Pillar** | [`stacks/stack_patterns_master_guide.md`](stacks/stack_patterns_master_guide.md) | 4 Archetypes (1A, 1B, 2A, 2B, 3A, 3B, 4) | **14 Solved** (LC #20, #921, #1249, #1047, #71, #155, #232, #150, #394, #739, #503, #496, #84, #42) | 🟢 Completed |
| **Queue Pillar** | [`queues/queue_patterns_master_guide.md`](queues/queue_patterns_master_guide.md) | 4 Archetypes (5, 6, 7, 8) | **5 Solved** (LC #622, #641, #933, #239, #225) | 🟢 Completed |
| **TOTAL** | — | **8 Master Archetypes** | **19 Solved Problems** | **🟢 Topic 3 100%** |

---

## ⚠️ 8. Cross-Domain Ownership Boundaries

To eliminate cross-domain duplicate claims and preserve single-source authority:

1. **Queue using Stacks (LC #232):**
   - **Authoritative Owner:** **Stack Pillar (Archetype 4: State Invariant Tracking)**.
   - **Rationale:** Implemented via two stacks (`in_stack` and `out_stack`) demonstrating lazy amortized $\mathcal{O}(1)$ reversal transfer.
   - **Queue Pillar Status:** Referenced via cross-link only; never counted as a Queue solved problem.
2. **Stack using Queues (LC #225):**
   - **Authoritative Owner:** **Queue Pillar (Archetype 8: Queue State Simulation)**.
   - **Rationale:** Implemented via single-queue cyclic rotation: appending $x$ and rotating $(N-1)$ elements from front to rear.
   - **Stack Pillar Status:** Referenced via cross-link only; never counted as a Stack solved problem.
3. **Sliding Window Extrema (LC #239):**
   - **Authoritative Owner:** **Queue Pillar (Archetype 7: Monotonic Deque)**.
   - **Rationale:** Requires double-ended operations (`popleft()` for index expiration, `pop()` for monotonic decreasing dominance).
