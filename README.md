# 🧠 DSA in Python — SDE Interview Prep

> **Learner:** Practical mind, visual learner, strong Python developer  
> **Goal:** Crack DSA rounds at Tier-1 product-based companies  
> **Started:** 2026-08-06  
> **Current Focus:** [Topic 6 — Heaps](06_heaps/README.md) (Priority Queues, Binary Heaps, Top-K Elements, Streaming Median)

---

## 📊 Progress Tracker

| # | Topic | Status | Problems Solved | Confidence | Notes & Practice |
|---|---|---|---|---|---|
| 0 | Fundamentals (Big-O, Recursion) | 🟢 Completed | 3 | 🟩🟩🟩🟩🟩 | [`00_fundamentals/`](00_fundamentals/README.md) |
| 1 | Arrays & Strings | 🟢 Completed | 23 | 🟩🟩🟩🟩🟩 | [`01_arrays_strings/`](01_arrays_strings/README.md) |
| 2 | Linked Lists | 🟢 Completed | 15 | 🟩🟩🟩🟩🟩 | [`02_linked_lists/`](02_linked_lists/README.md) |
| 3 | Stacks & Queues | 🟢 Completed | 19 | 🟩🟩🟩🟩🟩 | [`03_stacks_queues/`](03_stacks_queues/README.md) |
| 4 | Hashing | ⏸️ Paused (Core Done) | 1 | 🟩⬜⬜⬜⬜ | [`04_hashing/`](04_hashing/README.md) |
| 5 | Trees | 🟢 Completed | 15 | 🟩🟩🟩🟩🟩 | [`05_trees/`](05_trees/README.md) |
| 6 | Heaps | 🟡 Next Target | 0 | ⬜⬜⬜⬜⬜ | [`06_heaps/`](06_heaps/README.md) |
| 7 | Graphs | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`07_graphs/`](07_graphs/README.md) |
| 8 | Tries | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`08_tries/`](08_tries/README.md) |
| 9 | Dynamic Programming | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`09_dynamic_programming/`](09_dynamic_programming/README.md) |
| 10 | Greedy | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`10_greedy/`](10_greedy/README.md) |
| 11 | Backtracking | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`11_backtracking/`](11_backtracking/README.md) |
| 12 | Sorting & Searching | 🔴 Not Started | 0 | ⬜⬜⬜⬜⬜ | [`12_sorting_searching/`](12_sorting_searching/README.md) |

**Legend:** 🔴 Not Started · 🟡 Learning · 🔵 Practicing · 🟢 Confident

---

## 📁 Folder Guide

Each topic folder contains:

- **`notes/`** — In-depth concept notes, pattern decision trees, and cheat sheets (organized by pattern subfolder)
- **`code/`** — Modular Python solution files categorized by subpackage
- **`visualizations/`** — ASCII execution traces, box drawings, and state transitions

Key Master References:
- 🗺️ **[Array Patterns Master Guide & 30s Cheat Sheet](01_arrays_strings/notes/array_patterns_master_guide.md)**
- 🧮 **[Prefix Sum Master Overview & Target Matrix](01_arrays_strings/notes/prefix_sum.md)**
- 🔗 **[Linked List Master Guide & 30s Decision Tree](02_linked_lists/notes/linked_list_master_guide.md)**
- 🧠 **[Python Pointers & Heap Memory Architecture](02_linked_lists/notes/singly_linked_list/00_python_pointers_and_memory_model.md)**
- 📓 **[NotebookLM Agentic RAG Journal](notebook.md)**
- 📜 **[DSA Learning System Constitution (AGENTS.md)](AGENTS.md)**

---

## 🏆 Completed Milestones in Topic 2 (Linked Lists — 15 Solved)

1. **Design Singly Linked List** — LeetCode #707 ([`01_singly_linked_list_design.py`](02_linked_lists/code/singly_linked_list/01_singly_linked_list_design.py))
2. **Reverse Linked List (In-Place 3-Pointer)** — LeetCode #206 ([`02_lc206_reverse_linked_list.py`](02_linked_lists/code/singly_linked_list/02_lc206_reverse_linked_list.py))
3. **Remove Linked List Elements (Sentinel Dummy Node)** — LeetCode #203 ([`03_lc203_remove_elements.py`](02_linked_lists/code/singly_linked_list/03_lc203_remove_elements.py))
4. **Merge Two Sorted Lists (The Zipper Merge)** — LeetCode #21 ([`04_lc21_merge_two_sorted_lists.py`](02_linked_lists/code/singly_linked_list/04_lc21_merge_two_sorted_lists.py))
5. **Remove Nth Node From End of List (Fixed Caliper Gap)** — LeetCode #19 ([`05_lc19_remove_nth_node_from_end.py`](02_linked_lists/code/singly_linked_list/05_lc19_remove_nth_node_from_end.py))
6. **Reverse Linked List II (Subsegment Head-Insertion)** — LeetCode #92 ([`06_lc92_reverse_linked_list_ii.py`](02_linked_lists/code/singly_linked_list/06_lc92_reverse_linked_list_ii.py))
7. **Middle of the Linked List (Fast & Slow 2x/1x)** — LeetCode #876 ([`07_lc876_middle_of_linked_list.py`](02_linked_lists/code/fast_slow_pointers/07_lc876_middle_of_linked_list.py))
8. **Linked List Cycle (Floyd's Tortoise & Hare)** — LeetCode #141 ([`08_lc141_linked_list_cycle.py`](02_linked_lists/code/fast_slow_pointers/08_lc141_linked_list_cycle.py))
9. **Linked List Cycle II (Cycle Entrance $L_1 = C - L_2$)** — LeetCode #142 ([`09_lc142_linked_list_cycle_ii.py`](02_linked_lists/code/fast_slow_pointers/09_lc142_linked_list_cycle_ii.py))
10. **Palindrome Linked List (Composite Midpoint + Reversal)** — LeetCode #234 ([`10_lc234_palindrome_linked_list.py`](02_linked_lists/code/fast_slow_pointers/10_lc234_palindrome_linked_list.py))
11. **Reorder List (Midpoint + In-Place Reversal + Zipper Interleave)** — LeetCode #143 ([`11_lc143_reorder_list.py`](02_linked_lists/code/fast_slow_pointers/11_lc143_reorder_list.py))
12. **Design Browser History (Bidirectional Navigation & Forward Severance)** — LeetCode #1472 ([`12_lc1472_design_browser_history.py`](02_linked_lists/code/doubly_linked_list/12_lc1472_design_browser_history.py))
13. **Flatten a Multilevel Doubly Linked List (Accordion Unfold & Branch Splicing)** — LeetCode #430 ([`13_lc430_flatten_multilevel_doubly_linked_list.py`](02_linked_lists/code/doubly_linked_list/13_lc430_flatten_multilevel_doubly_linked_list.py))
14. **LRU Cache (Hash Map + Doubly Linked List Composite Design)** — LeetCode #146 ([`14_lc146_lru_cache.py`](02_linked_lists/code/doubly_linked_list/14_lc146_lru_cache.py))
15. **LFU Cache (Dynamic Frequency Buckets + LRU Tie-Breaker)** — LeetCode #460 ([`15_lc460_lfu_cache.py`](02_linked_lists/code/doubly_linked_list/15_lc460_lfu_cache.py))

---

## 🏆 Completed Milestones in Topic 3 (Stacks & Queues — 19 Solved)

1. **Valid Parentheses (LIFO Delimiter Symmetry & Invertible Mapping)** — LeetCode #20 ([`01_lc20_valid_parentheses.py`](03_stacks_queues/code/stacks/stack_matching/01_lc20_valid_parentheses.py))
2. **Minimum Add to Make Parentheses Valid (Unmatched Surplus vs Deficit)** — LeetCode #921 ([`02_lc921_minimum_add_to_make_parentheses_valid.py`](03_stacks_queues/code/stacks/stack_matching/02_lc921_minimum_add_to_make_parentheses_valid.py))
3. **Minimum Remove to Make Valid Parentheses (Index-Stack Paradigm & String Reconstruction)** — LeetCode #1249 ([`03_lc1249_minimum_remove_to_make_valid_parentheses.py`](03_stacks_queues/code/stacks/stack_matching/03_lc1249_minimum_remove_to_make_valid_parentheses.py))
4. **Remove All Adjacent Duplicates In String (LIFO Neighbor Annihilation)** — LeetCode #1047 ([`04_lc1047_remove_all_adjacent_duplicates_in_string.py`](03_stacks_queues/code/stacks/stack_reduction/04_lc1047_remove_all_adjacent_duplicates_in_string.py))
5. **Simplify Path (Hierarchical Directory Backtracking & Root Protection)** — LeetCode #71 ([`05_lc71_simplify_path.py`](03_stacks_queues/code/stacks/stack_reduction/05_lc71_simplify_path.py))
6. **Min Stack (Auxiliary State Snapshot & Sparse Twin Stack)** — LeetCode #155 ([`06_lc155_min_stack.py`](03_stacks_queues/code/stacks/stack_state_tracking/06_lc155_min_stack.py))
7. **Implement Queue using Stacks (Dual-Stack FIFO Simulation & Lazy Inversion)** — LeetCode #232 ([`07_lc232_implement_queue_using_stacks.py`](03_stacks_queues/code/stacks/stack_state_tracking/07_lc232_implement_queue_using_stacks.py))
8. **Evaluate Reverse Polish Notation (Postfix Stack Machine & Zero-Truncation)** — LeetCode #150 ([`08_lc150_evaluate_reverse_polish_notation.py`](03_stacks_queues/code/stacks/stack_expression_parsing/08_lc150_evaluate_reverse_polish_notation.py))
9. **Decode String (Context Stashing Stack & Nested Multiplier Unfolding)** — LeetCode #394 ([`09_lc394_decode_string.py`](03_stacks_queues/code/stacks/stack_expression_parsing/09_lc394_decode_string.py))
10. **Daily Temperatures (Monotonic Decreasing Index Stack & Waiting Resolution)** — LeetCode #739 ([`10_lc739_daily_temperatures.py`](03_stacks_queues/code/stacks/stack_monotonic/10_lc739_daily_temperatures.py))
11. **Next Greater Element II (Circular Monotonic Stack & Virtual Doubling)** — LeetCode #503 ([`11_lc503_next_greater_element_ii.py`](03_stacks_queues/code/stacks/stack_monotonic/11_lc503_next_greater_element_ii.py))
12. **Next Greater Element I (Monotonic Decreasing Stack & Hash Map Materialization)** — LeetCode #496 ([`12_lc496_next_greater_element_i.py`](03_stacks_queues/code/stacks/stack_monotonic/12_lc496_next_greater_element_i.py))
13. **Largest Rectangle in Histogram (Monotonic Increasing Stack & Boundary Invariant $W = R - L - 1$)** — LeetCode #84 ([`13_lc84_largest_rectangle_in_histogram.py`](03_stacks_queues/code/stacks/stack_monotonic/13_lc84_largest_rectangle_in_histogram.py))
14. **Trapping Rain Water (Horizontal Layer Bounding & Monotonic Decreasing Stack)** — LeetCode #42 ([`14_lc42_trapping_rain_water.py`](03_stacks_queues/code/stacks/stack_monotonic/14_lc42_trapping_rain_water.py))
15. **Design Circular Queue (Fixed-Size Ring Buffer & Modulo Pointer Wrapping)** — LeetCode #622 ([`15_lc622_design_circular_queue.py`](03_stacks_queues/code/queues/queue_circular/15_lc622_design_circular_queue.py))
16. **Design Circular Deque (Bidirectional Modulo Ring Buffer)** — LeetCode #641 ([`16_lc641_design_circular_deque.py`](03_stacks_queues/code/queues/queue_circular/16_lc641_design_circular_deque.py))
17. **Number of Recent Calls (Sliding Time Window Stream Queue)** — LeetCode #933 ([`17_lc933_number_of_recent_calls.py`](03_stacks_queues/code/queues/queue_fundamentals/17_lc933_number_of_recent_calls.py))
18. **Sliding Window Maximum (Monotonic Decreasing Deque & Bidirectional Pruning)** — LeetCode #239 ([`18_lc239_sliding_window_maximum.py`](03_stacks_queues/code/queues/queue_monotonic_deque/18_lc239_sliding_window_maximum.py))
19. **Implement Stack using Queues (Single-Queue Cyclic Rotation)** — LeetCode #225 ([`19_lc225_implement_stack_using_queues.py`](03_stacks_queues/code/queues/queue_fundamentals/19_lc225_implement_stack_using_queues.py))

---

## 🏆 Completed Milestones in Topic 4 (Hashing — 1 Solved)

1. **Design HashMap (Separate Chaining with Prime Modulo & Sentinel Linked List)** — LeetCode #706 ([`01_lc706_design_hashmap.py`](04_hashing/code/hash_table_design/01_lc706_design_hashmap.py))

---

## 🏆 Completed Milestones in Topic 5 (Trees — 15 Solved)

1. **Binary Tree Inorder Traversal (LNR Recursion & Left-Spine Stack Walk)** — LeetCode #94 ([`01_lc94_binary_tree_inorder_traversal.py`](05_trees/code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py))
2. **Maximum Depth of Binary Tree (Bottom-Up Postorder Divide & Conquer)** — LeetCode #104 ([`04_lc104_maximum_depth_of_binary_tree.py`](05_trees/code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py))
3. **Invert Binary Tree (In-Place Pointer Mutation & Mirror Reflection)** — LeetCode #226 ([`05_lc226_invert_binary_tree.py`](05_trees/code/tree_properties/05_lc226_invert_binary_tree.py))
4. **Diameter of Binary Tree (The Dual Responsibility Pattern & Apex Bridge)** — LeetCode #543 ([`06_lc543_diameter_of_binary_tree.py`](05_trees/code/tree_properties/06_lc543_diameter_of_binary_tree.py))
5. **Balanced Binary Tree (The Sentinel Short-Circuit Pattern & AVL Condition)** — LeetCode #110 ([`07_lc110_balanced_binary_tree.py`](05_trees/code/tree_properties/07_lc110_balanced_binary_tree.py))
6. **Symmetric Tree (The Cross-Branch Mirror Reflection Pattern & Dual-Pointer Recursion)** — LeetCode #101 ([`08_lc101_symmetric_tree.py`](05_trees/code/tree_properties/08_lc101_symmetric_tree.py))
7. **Binary Tree Level Order Traversal (FIFO Queue Wavefront & Frozen Level Snapshot)** — LeetCode #102 ([`02_lc102_binary_tree_level_order_traversal.py`](05_trees/code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py))
8. **Binary Tree Zigzag Level Order Traversal (Serpentine Wavefront & Output Inversion)** — LeetCode #103 ([`03_lc103_binary_tree_zigzag_level_order.py`](05_trees/code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py))
9. **Search in a Binary Search Tree (Branch Elimination & Iterative Pointer Walk)** — LeetCode #700 ([`09_lc700_search_in_bst.py`](05_trees/code/binary_search_tree/09_lc700_search_in_bst.py))
10. **Validate Binary Search Tree (Preorder Range Bounding & Ancestral Interval)** — LeetCode #98 ([`10_lc98_validate_binary_search_tree.py`](05_trees/code/binary_search_tree/10_lc98_validate_binary_search_tree.py))
11. **Lowest Common Ancestor of a BST (River Fork Divergence & Iterative Pointer Walk)** — LeetCode #235 ([`11_lc235_lca_of_bst.py`](05_trees/code/binary_search_tree/11_lc235_lca_of_bst.py))
12. **Kth Smallest Element in a BST (Inorder Monotonicity & Early Termination)** — LeetCode #230 ([`13_lc230_kth_smallest_in_bst.py`](05_trees/code/binary_search_tree/13_lc230_kth_smallest_in_bst.py))
13. **Lowest Common Ancestor of a Binary Tree (Postorder Divide & Conquer Bubbling)** — LeetCode #236 ([`12_lc236_lca_of_binary_tree.py`](05_trees/code/binary_search_tree/12_lc236_lca_of_binary_tree.py))
14. **Construct Binary Tree from Preorder and Inorder Traversal (Dual-Array Partitioning & Preorder Cursor)** — LeetCode #105 ([`14_lc105_build_tree_preorder_inorder.py`](05_trees/code/tree_construction/14_lc105_build_tree_preorder_inorder.py))
15. **Serialize and Deserialize Binary Tree (Preorder DFS String Stream Codec & Null Sentinels)** — LeetCode #297 ([`15_lc297_serialize_deserialize_tree.py`](05_trees/code/tree_construction/15_lc297_serialize_deserialize_tree.py))





