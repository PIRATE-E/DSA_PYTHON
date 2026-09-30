# 📚 Topic 3 — Stacks & Queues

## 🌍 Real-World Hook

> "Ctrl+Z (undo) is a stack — last action in, first action out. A printer queue is a queue — first document in, first document printed."

- **Call stack** — when your Python function calls another function, it pushes onto the call stack
- **Browser tabs** — recently closed tabs = stack
- **Message queues** (RabbitMQ, Kafka) — producer/consumer pattern = queue

## 🎯 Learning Objectives

- [x] Implement stack using array and linked list
- [x] Understand monotonic stack pattern (LC #739, #84, #42)
- [x] Solve balanced parentheses and reduction problems (LC #20, #921, #1047, #71)
- [x] Maintain constant-time state invariant / Min Stack (LC #155)
- [x] Implement a queue using two stacks (LC #232)
- [x] Implement circular queue / ring buffer with modulo arithmetic (LC #622)
- [x] Implement circular deque / bidirectional ring buffer with modulo arithmetic (LC #641)
- [x] Implement queue using linked nodes and CPython `collections.deque`
- [x] Solve stream rate limiting / window buffer problems (LC #933)
- [x] Master monotonic deque sliding window optimization (LC #239)
- [x] Implement stack using queues with single-queue cyclic rotation (LC #225)

> **Master Umbrella Cheat Sheet:** [`notes/stacks_and_queues_master_guide.md`](notes/stacks_and_queues_master_guide.md)  
> **Deciding Factor Guide:** [`notes/monotonic_stack_vs_queue.md`](notes/monotonic_stack_vs_queue.md) — 30s Monotonic Stack vs Monotonic Deque Disqualification Matrix.  
> Stacks prioritize **RECENCY** (LIFO: undo, AST parsing, monotonic spans). Queues prioritize **FAIRNESS** (FIFO: arrival streams, ring buffers, sliding windows).

## 📈 Cognitive Difficulty & Pedagogical Progression

Topic 3 sequences problems by cognitive load across two distinct structural pillars—from simple single-ended matching to double-ended sliding window optimization:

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
             PILLAR 1: STACKS (14 Solved 🟢)                 PILLAR 2: QUEUES (5 Solved 🟢)
             Gentle ───► Moderate ───► Steep                Gentle ───► Moderate ──► Boss
```

| Pillar | Sequence Order | Cognitive Curve | Focus & Mental Model | Cheat Sheet |
| :--- | :--- | :--- | :--- | :--- |
| **Pillar 1: Stacks (🟢 Completed)** | Archetype 1 $\to$ 4 $\to$ 2 $\to$ 3 | Gentle $\to$ Moderate $\to$ Steep | LIFO Reductions, State Invariants, Parsers, Monotonic Extrema | [`notes/stacks/stack_patterns_master_guide.md`](notes/stacks/stack_patterns_master_guide.md) |
| **Pillar 2: Queues (🟢 Completed)** | Archetype 5 $\to$ 6 $\to$ 7 | Gentle $\to$ Moderate $\to$ Boss | Circular Ring Buffer, FIFO Streams, Monotonic Deque Windows | [`notes/queues/queue_patterns_master_guide.md`](notes/queues/queue_patterns_master_guide.md) |

## 🏆 Problem Catalog

| # | Problem | Archetype | Subpackage / Code File | Status | Runtime | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Valid Parentheses** (LC #20) | Archetype 1A: Delimiter Matching | [`code/stacks/stack_matching/01_lc20_valid_parentheses.py`](code/stacks/stack_matching/01_lc20_valid_parentheses.py) | 🟢 Accepted | 0ms (100%) | [`notes/stacks/delimiter_matching/01_valid_parentheses.md`](notes/stacks/delimiter_matching/01_valid_parentheses.md) |
| **02** | **Minimum Add to Make Parentheses Valid** (LC #921) | Archetype 1A: Delimiter Matching | [`code/stacks/stack_matching/02_lc921_minimum_add_to_make_parentheses_valid.py`](code/stacks/stack_matching/02_lc921_minimum_add_to_make_parentheses_valid.py) | 🟢 Accepted | 0ms (100%) | [`notes/stacks/delimiter_matching/02_minimum_add_valid_parentheses.md`](notes/stacks/delimiter_matching/02_minimum_add_valid_parentheses.md) |
| **03** | **Minimum Remove to Make Valid Parentheses** (LC #1249) | Archetype 1A: Delimiter Matching | [`code/stacks/stack_matching/03_lc1249_minimum_remove_to_make_valid_parentheses.py`](code/stacks/stack_matching/03_lc1249_minimum_remove_to_make_valid_parentheses.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/delimiter_matching/03_minimum_remove_valid_parentheses.md`](notes/stacks/delimiter_matching/03_minimum_remove_valid_parentheses.md) |
| **04** | **Remove All Adjacent Duplicates In String** (LC #1047) | Archetype 1B: Adjacent Reduction | [`code/stacks/stack_reduction/04_lc1047_remove_all_adjacent_duplicates_in_string.py`](code/stacks/stack_reduction/04_lc1047_remove_all_adjacent_duplicates_in_string.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/adjacent_reduction/01_remove_adjacent_duplicates.md`](notes/stacks/adjacent_reduction/01_remove_adjacent_duplicates.md) |
| **05** | **Simplify Path** (LC #71) | Archetype 1B: Path Normalization | [`code/stacks/stack_reduction/05_lc71_simplify_path.py`](code/stacks/stack_reduction/05_lc71_simplify_path.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/adjacent_reduction/02_simplify_path.md`](notes/stacks/adjacent_reduction/02_simplify_path.md) |
| **06** | **Min Stack** (LC #155) | Archetype 4: State Invariant Tracking | [`code/stacks/stack_state_tracking/06_lc155_min_stack.py`](code/stacks/stack_state_tracking/06_lc155_min_stack.py) | 🟢 Accepted | Optimal $O(1)$ | [`notes/stacks/state_tracking/01_min_stack.md`](notes/stacks/state_tracking/01_min_stack.md) |
| **07** | **Implement Queue using Stacks** (LC #232) | Archetype 4: State Invariant Tracking | [`code/stacks/stack_state_tracking/07_lc232_implement_queue_using_stacks.py`](code/stacks/stack_state_tracking/07_lc232_implement_queue_using_stacks.py) | 🟢 Accepted | Amortized $O(1)$ | [`notes/stacks/state_tracking/02_queue_using_stacks.md`](notes/stacks/state_tracking/02_queue_using_stacks.md) |
| **08** | **Evaluate Reverse Polish Notation** (LC #150) | Archetype 2A: Expression Evaluation | [`code/stacks/stack_expression_parsing/08_lc150_evaluate_reverse_polish_notation.py`](code/stacks/stack_expression_parsing/08_lc150_evaluate_reverse_polish_notation.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/expression_parsing/01_evaluate_rpn.md`](notes/stacks/expression_parsing/01_evaluate_rpn.md) |
| **09** | **Decode String** (LC #394) | Archetype 2B: Nested State Decoding | [`code/stacks/stack_expression_parsing/09_lc394_decode_string.py`](code/stacks/stack_expression_parsing/09_lc394_decode_string.py) | 🟢 Accepted | Optimal $O(M)$ | [`notes/stacks/expression_parsing/02_decode_string.md`](notes/stacks/expression_parsing/02_decode_string.md) |
| **10** | **Daily Temperatures** (LC #739) | Archetype 3A: Monotonic Stack | [`code/stacks/stack_monotonic/10_lc739_daily_temperatures.py`](code/stacks/stack_monotonic/10_lc739_daily_temperatures.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/monotonic_stack/01_daily_temperatures.md`](notes/stacks/monotonic_stack/01_daily_temperatures.md) |
| **11** | **Next Greater Element II** (LC #503) | Archetype 3A: Circular Monotonic Stack | [`code/stacks/stack_monotonic/11_lc503_next_greater_element_ii.py`](code/stacks/stack_monotonic/11_lc503_next_greater_element_ii.py) | 🟢 Accepted | 23ms (Optimal) | [`notes/stacks/monotonic_stack/02_next_greater_element_ii.md`](notes/stacks/monotonic_stack/02_next_greater_element_ii.md) |
| **12** | **Next Greater Element I** (LC #496) | Archetype 3A: Subset Query Mapping | [`code/stacks/stack_monotonic/12_lc496_next_greater_element_i.py`](code/stacks/stack_monotonic/12_lc496_next_greater_element_i.py) | 🟢 Accepted | Optimal $O(N + M)$ | [`notes/stacks/monotonic_stack/03_next_greater_element_i.md`](notes/stacks/monotonic_stack/03_next_greater_element_i.md) |
| **13** | **Largest Rectangle in Histogram** (LC #84) | Archetype 3B: Monotonic Increasing Stack | [`code/stacks/stack_monotonic/13_lc84_largest_rectangle_in_histogram.py`](code/stacks/stack_monotonic/13_lc84_largest_rectangle_in_histogram.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/monotonic_stack/04_largest_rectangle_in_histogram.md`](notes/stacks/monotonic_stack/04_largest_rectangle_in_histogram.md) |
| **14** | **Trapping Rain Water** (LC #42) | Archetype 3C: Trough Bounding & Water Trapping | [`code/stacks/stack_monotonic/14_lc42_trapping_rain_water.py`](code/stacks/stack_monotonic/14_lc42_trapping_rain_water.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/stacks/monotonic_stack/05_trapping_rain_water.md`](notes/stacks/monotonic_stack/05_trapping_rain_water.md) |
| **15** | **Design Circular Queue** (LC #622) | Archetype 5: Ring Buffer Modulo Pointers | [`code/queues/queue_circular/15_lc622_design_circular_queue.py`](code/queues/queue_circular/15_lc622_design_circular_queue.py) | 🟢 Accepted | Optimal $O(1)$ | [`notes/queues/circular_queue/01_circular_queue_ring_buffer.md`](notes/queues/circular_queue/01_circular_queue_ring_buffer.md) |
| **16** | **Design Circular Deque** (LC #641) | Archetype 5: Bidirectional Ring Buffer | [`code/queues/queue_circular/16_lc641_design_circular_deque.py`](code/queues/queue_circular/16_lc641_design_circular_deque.py) | 🟢 Accepted | Optimal $O(1)$ | [`notes/queues/circular_queue/02_circular_deque_bidirectional_ring.md`](notes/queues/circular_queue/02_circular_deque_bidirectional_ring.md) |
| **17** | **Number of Recent Calls** (LC #933) | Archetype 6: FIFO Stream Rate Limiting | [`code/queues/queue_fundamentals/17_lc933_number_of_recent_calls.py`](code/queues/queue_fundamentals/17_lc933_number_of_recent_calls.py) | 🟢 Accepted | Optimal Amortized $O(1)$ | [`notes/queues/queue_fundamentals/02_sliding_window_stream_recent_calls.md`](notes/queues/queue_fundamentals/02_sliding_window_stream_recent_calls.md) |
| **18** | **Sliding Window Maximum** (LC #239) | Archetype 7: Monotonic Deque | [`code/queues/queue_monotonic_deque/18_lc239_sliding_window_maximum.py`](code/queues/queue_monotonic_deque/18_lc239_sliding_window_maximum.py) | 🟢 Accepted | Optimal $O(N)$ | [`notes/queues/monotonic_deque/01_sliding_window_maximum.md`](notes/queues/monotonic_deque/01_sliding_window_maximum.md) |
| **19** | **Implement Stack using Queues** (LC #225) | Archetype 8: Queue State Simulation | [`code/queues/queue_fundamentals/19_lc225_implement_stack_using_queues.py`](code/queues/queue_fundamentals/19_lc225_implement_stack_using_queues.py) | 🟢 Accepted | Optimal $O(N)$ push, $O(1)$ pop | [`notes/queues/queue_fundamentals/03_implement_stack_using_queues.md`](notes/queues/queue_fundamentals/03_implement_stack_using_queues.md) |

## 📂 Structure

```
03_stacks_queues/
├── README.md
├── notes/
│   ├── README.md                        # Master Notes Navigation Hub
│   ├── stacks/                          # Stacks Domain Pillar
│   │   ├── README.md                    # Stacks Navigation Index & Taxonomy
│   │   ├── stack_patterns_master_guide.md # Master 30s Stack Decision Tree
│   │   ├── delimiter_matching/          # Archetype 1A Subpackage Notes
│   │   ├── adjacent_reduction/          # Archetype 1B Subpackage Notes
│   │   ├── state_tracking/              # Archetype 4 Subpackage Notes
│   │   ├── expression_parsing/          # Archetype 2 Subpackage Notes
│   │   └── monotonic_stack/             # Archetype 3 Subpackage Notes
│   │       ├── README.md
│   │       ├── 01_daily_temperatures.md
│   │       ├── 02_next_greater_element_ii.md
│   │       ├── 03_next_greater_element_i.md
│   │       ├── 04_largest_rectangle_in_histogram.md
│   │       └── 05_trapping_rain_water.md
│   └── queues/                          # Queues Domain Pillar
│       ├── README.md                    # Queues Navigation Index & Taxonomy
│       ├── queue_patterns_master_guide.md # Master 30s Queue Decision Tree
│       ├── queue_fundamentals/          # Archetype 6 & 8 (FIFO Streams & Queue Simulation)
│       │   ├── README.md
│       │   ├── 01_queue_anatomy_and_python_deque.md
│       │   ├── 02_sliding_window_stream_recent_calls.md
│       │   └── 03_implement_stack_using_queues.md
│       ├── circular_queue/              # Archetype 5 (Ring Buffers LC #622, LC #641)
│       │   ├── README.md
│       │   ├── 01_circular_queue_ring_buffer.md
│       │   └── 02_circular_deque_bidirectional_ring.md
│       └── monotonic_deque/             # Archetype 7 (Sliding Window Deque LC #239)
│           ├── README.md
│           └── 01_sliding_window_maximum.md
├── code/
│   ├── stacks/                          # Stacks Implementation Pillar
│   │   ├── stack_matching/
│   │   │   ├── 01_lc20_valid_parentheses.py
│   │   │   ├── 02_lc921_minimum_add_to_make_parentheses_valid.py
│   │   │   └── 03_lc1249_minimum_remove_to_make_valid_parentheses.py
│   │   ├── stack_reduction/
│   │   │   ├── 04_lc1047_remove_all_adjacent_duplicates_in_string.py
│   │   │   └── 05_lc71_simplify_path.py
│   │   ├── stack_state_tracking/
│   │   │   ├── 06_lc155_min_stack.py
│   │   │   └── 07_lc232_implement_queue_using_stacks.py
│   │   ├── stack_expression_parsing/
│   │   │   ├── 08_lc150_evaluate_reverse_polish_notation.py
│   │   │   └── 09_lc394_decode_string.py
│   │   └── stack_monotonic/
│   │       ├── 10_lc739_daily_temperatures.py
│   │       ├── 11_lc503_next_greater_element_ii.py
│   │       ├── 12_lc496_next_greater_element_i.py
│   │       ├── 13_lc84_largest_rectangle_in_histogram.py
│   │       └── 14_lc42_trapping_rain_water.py
│   └── queues/                          # Queues Implementation Pillar
│       ├── queue_fundamentals/
│       │   ├── 17_lc933_number_of_recent_calls.py
│       │   └── 19_lc225_implement_stack_using_queues.py
│       ├── queue_circular/
│       │   ├── 15_lc622_design_circular_queue.py
│       │   └── 16_lc641_design_circular_deque.py
│       └── queue_monotonic_deque/
│           └── 18_lc239_sliding_window_maximum.py
└── visualizations/                      # Execution traces and diagrams
```
