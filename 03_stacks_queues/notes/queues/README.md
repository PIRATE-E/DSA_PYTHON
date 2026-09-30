# 🗄️ Queues Domain — Navigation Index & Archetype Taxonomy

> **Master Guide:** [`queue_patterns_master_guide.md`](queue_patterns_master_guide.md)  
> **Domain Status:** 🟢 Completed (5 Problems Solved across 3 Archetypes)

---

## 📂 Queues Subpackage Index

| # | Archetype Family | Core Focus & Invariant | Subdomain Folder | Status | Problems Planned / Solved |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Archetype 5: Circular Queue & Ring Buffers** | Fixed-capacity modulo pointer arithmetic `(tail + 1) % K` | [`circular_queue/`](circular_queue/README.md) | 🟢 2 Solved | LC #622, LC #641 |
| **2** | **Archetype 6: Queue Fundamentals & Streams** | FIFO contract, CPython block list internals, time window queues | [`queue_fundamentals/`](queue_fundamentals/README.md) | 🟢 2 Solved | LC #933, LC #225, Custom Linked Queue |
| **3** | **Archetype 7: Monotonic Deque** | Double-ended candidate pruning over sliding windows | [`monotonic_deque/`](monotonic_deque/README.md) | 🟢 1 Solved | LC #239 (Sliding Window Maximum) |

---

## 📈 Cognitive Difficulty & Learning Sequence

```text
Cognitive Difficulty Curve: Queues Domain
========================================================================================
Complexity
   ▲
   │                                                                 [Archetype 7]
   │                                                             Monotonic Deque Window
   │                                                              (LC #239, LC #862)
   │                                                                       ▲
   │                                                                       │
   │                                                    [Archetype 6]      │
   │                                                   FIFO Stream Queue   │
   │                                                    (LC #933, LC #346) │
   │                                                           ▲           │
   │                                [Archetype 5]              │           │
   │                              Circular Ring Buffer         │           │
   │                               (LC #622, LC #641)          │           │
   │                                       ▲                   │           │
   └───────────────────────────────────────┴───────────────────┴───────────┴────────►
                                        Phase 5                 Phase 6     Phase 7
                                     (Bounded HW)             (Streaming)  (Final Boss)
                                     Gentle Slope              Moderate       Steep
```

### Strategic Learning Path:
1. **Phase 5: Ring Buffer Hardware Memory (LC #622):** Master fixed-array modulo wrapping `(tail + 1) % K` and disambiguate empty vs full states.
2. **Phase 6: FIFO Stream Buffering (LC #933):** Transition to unbounded data streams and CPython `collections.deque` amortized $\mathcal{O}(1)$ block-list mechanics.
3. **Phase 7: Monotonic Deque Window Titan (LC #239):** Reach peak double-ended mastery with bidirectional pruning.
