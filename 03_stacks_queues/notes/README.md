# 📚 Topic 3: Stacks & Queues — Notes Navigation Hub

> **Two-Pillar Architecture:** Stacks (LIFO) and Queues (FIFO) represent complementary memory access models. This directory is strictly divided into two dedicated subdomains.

---

## 🏛️ Domain Hub Navigation

| Domain Pillar | Core Paradigm & Mental Model | Subdomains Included | Master Cheat Sheet & Decision Tree |
| :--- | :--- | :--- | :--- |
| **🥞 Stacks Domain** (`stacks/`) | **LIFO (Last-In, First-Out)**<br>Single-ended access (Top only) | Delimiter Matching, Adjacent Reduction, State Tracking, Expression Parsing, Monotonic Stack | [`stacks/stack_patterns_master_guide.md`](stacks/stack_patterns_master_guide.md) |
| **🗄️ Queues Domain** (`queues/`) | **FIFO (First-In, First-Out)**<br>Double-ended access (Front & Rear) | Queue Fundamentals & CPython Deque, Circular Ring Buffers, Monotonic Deques | [`queues/queue_patterns_master_guide.md`](queues/queue_patterns_master_guide.md) |
| **🥞🗄️ Unified Umbrella** | **Recency vs Fairness Dichotomy**<br>Universal Decision Tree | Both Stacks (14 solved) and Queues (in progress) | [`stacks_and_queues_master_guide.md`](stacks_and_queues_master_guide.md) |

---

## 📈 Cognitive Difficulty & Pedagogical Progression

Topic 3 sequences problems by cognitive load—from single-ended delimiter matching up to double-ended sliding window optimization:

```text
Cognitive Difficulty Comparison: Stacks vs Queues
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
             PILLAR 1: STACKS (14 Solved 🟢)                 PILLAR 2: QUEUES (Active 🟡)
             Gentle ───► Moderate ───► Steep                Gentle ───► Moderate ──► Boss
```

### Strategic Pillar Roadmap:
- **Stacks Pillar (Phase 1 to 4 — 🟢 Completed):** Delimiter Matching (LC #20) $\to$ State Tracking (LC #155, #232) $\to$ Parsers (LC #150, #394) $\to$ Monotonic Stack (LC #739, #84, #42).
- **Queues Pillar (Phase 5 to 7 — 🟢 Completed):** Ring Buffer Hardware Memory (LC #622, #641) $\to$ Stream Rate Limiting (LC #933) $\to$ Monotonic Deque Window Titan (LC #239).

---

## 📂 Subdirectory Architecture

```text
notes/
├── README.md                           # Master Notes Navigation Hub (This file)
├── stacks/                             # Dedicated Stacks Subdomain Pillar
│   ├── README.md                       # Stacks Navigation Index & Taxonomy
│   ├── stack_patterns_master_guide.md  # Master 30s Stack Decision Tree
│   ├── delimiter_matching/             # Archetype 1A (LC #20, #921, #1249)
│   ├── adjacent_reduction/             # Archetype 1B (LC #1047, #71)
│   ├── state_tracking/                 # Archetype 4  (LC #155, #232)
│   ├── expression_parsing/             # Archetype 2  (LC #150, #394)
│   └── monotonic_stack/                # Archetype 3  (LC #739, #503, #496, #84, #42)
└── queues/                             # Dedicated Queues Subdomain Pillar
    ├── README.md                       # Queues Navigation Index & Taxonomy
    ├── queue_patterns_master_guide.md  # Master 30s Queue/Deque Decision Tree
    ├── queue_fundamentals/             # Archetype 6  (FIFO Mechanics & Deque Internals LC #933)
    ├── circular_queue/                 # Archetype 5  (Ring Buffer Modulo Pointers LC #622, #641)
    └── monotonic_deque/                # Archetype 7  (Sliding Window Maximum LC #239)
```
