# 🔗 Topic 2 — Linked Lists

> **Master Guide:** [Linked List Master Guide & 30s Decision Tree](notes/linked_list_master_guide.md)  
> **Status:** 🟢 Completed (15 / 15 Problems Mastered)  
> **Prerequisites:** `00_fundamentals` 🟢 Completed, `01_arrays_strings` 🟢 Completed
---

## 🎯 Learning Objectives

- [x] Master **Singly Linked List Memory Model** (Scavenger hunt heap nodes vs contiguous array memory)
- [x] Master **Python Pointer Architecture** (Rebinding `a = b` vs Mutation `a.next = b`, Anchor vs Cursor lifecycle, Whole-train hitch)
- [x] Master **Sentinel / Dummy Node Technique** (`dummy = ListNode(0, head)` to eliminate head edge cases)
- [x] Master **In-Place Pointer Reversal** (The 3-pointer dance: `prev`, `curr`, `nxt` in $O(1)$ space)
- [x] Master **The Zipper Merge** (Two-pointer comparison + Sentinel Dummy + Whole-Train Hitch)
- [x] Master **Fixed-Distance Caliper Two Pointers** (Lead & follower gap for $N^{\text{th}}$ from end)
- [x] Master **In-Place Subsegment Reversal** (Head-insertion leapfrog technique without outer severance)
- [x] Master **Fast & Slow Pointer Technique** (Middle of list, odd/even termination)
- [x] Master **Floyd's Tortoise & Hare Cycle Detection** (Relative speed closing gap by 1 node/tick)
- [x] Master **Cycle Entrance Derivation** (Floyd's mathematical proof $L_1 = C - L_2$)
- [x] Master **Doubly Linked Lists & $O(1)$ Node Eviction** (Bidirectional pointers for LRU Cache & LFU Cache)

---

## 📂 Modular Notes & Code Architecture

```text
02_linked_lists/
├── code/
│   ├── singly_linked_list/      # Foundational Singly List, Insertion, Deletion, Reversal, Merging
│   ├── fast_slow_pointers/      # Middle of List, Cycle Detection (Floyd's Tortoise & Hare), Cycle Start
│   └── doubly_linked_list/      # Doubly Linked List, LRU Cache building block
├── notes/
│   ├── linked_list_master_guide.md   # Master 30s Decision Tree & Pointer Invariant Cheat Sheet
│   ├── in_place_reversal.md          # Domain 2 Master Overview & Decision Matrix
│   ├── in_place_reversal/            # In-Place Reversal Subfolder (Archetypes 2A, 2B, 2C)
│   │   ├── README.md
│   │   ├── 01_whole_list_reversal.md
│   │   └── 02_subsegment_reversal.md
│   ├── fast_slow_pointers.md         # Domain 3 Master Overview & Decision Matrix
│   ├── fast_slow_pointers/           # Fast & Slow Pointers In-Depth Guides (Archetypes 3B, 3C)
│   │   ├── README.md                 # Domain Navigation Index
│   │   ├── 01_middle_of_list.md      # Hare (2x) & Tortoise (1x) Midpoint Finder
│   │   └── 02_cycle_detection_floyd.md # Floyd's Cycle Detection & Cycle Start Math ($a=c$)
│   └── doubly_linked_list/           # Doubly Linked List In-Depth Guides
│       ├── README.md                 # Domain Navigation Index
│       └── 01_doubly_invariants.md   # Bidirectional Pointers & O(1) Node Eviction
├── visualizations/
└── README.md                         # Topic 2 Master Index & Tracking
```

---

## 🗺️ Topic 2 Target Problem Itinerary

### 1. Singly Linked List & Reversals (`code/singly_linked_list/`)
- [x] **Design Singly Linked List** — LeetCode #707 ([`01_singly_linked_list_design.py`](code/singly_linked_list/01_singly_linked_list_design.py))
- [x] **Reverse Linked List** — LeetCode #206 ([`02_lc206_reverse_linked_list.py`](code/singly_linked_list/02_lc206_reverse_linked_list.py))
- [x] **Remove Linked List Elements** — LeetCode #203 ([`03_lc203_remove_elements.py`](code/singly_linked_list/03_lc203_remove_elements.py))
- [x] **Merge Two Sorted Lists** — LeetCode #21 ([`04_lc21_merge_two_sorted_lists.py`](code/singly_linked_list/04_lc21_merge_two_sorted_lists.py))
- [x] **Remove Nth Node From End of List** — LeetCode #19 ([`05_lc19_remove_nth_node_from_end.py`](code/singly_linked_list/05_lc19_remove_nth_node_from_end.py))
- [x] **Reverse Linked List II** — LeetCode #92 ([`06_lc92_reverse_linked_list_ii.py`](code/singly_linked_list/06_lc92_reverse_linked_list_ii.py))

### 2. Fast & Slow Pointers (`code/fast_slow_pointers/`)
- [x] **Middle of the Linked List** — LeetCode #876 ([`07_lc876_middle_of_linked_list.py`](code/fast_slow_pointers/07_lc876_middle_of_linked_list.py))
- [x] **Linked List Cycle** — LeetCode #141 ([`08_lc141_linked_list_cycle.py`](code/fast_slow_pointers/08_lc141_linked_list_cycle.py))
- [x] **Linked List Cycle II** — LeetCode #142 ([`09_lc142_linked_list_cycle_ii.py`](code/fast_slow_pointers/09_lc142_linked_list_cycle_ii.py))
- [x] **Palindrome Linked List** — LeetCode #234 ([`10_lc234_palindrome_linked_list.py`](code/fast_slow_pointers/10_lc234_palindrome_linked_list.py))
- [x] **Reorder List** — LeetCode #143 ([`11_lc143_reorder_list.py`](code/fast_slow_pointers/11_lc143_reorder_list.py))

### 3. Doubly Linked Lists & Advanced (`code/doubly_linked_list/`)
- [x] **Design Browser History** — LeetCode #1472 ([`12_lc1472_design_browser_history.py`](code/doubly_linked_list/12_lc1472_design_browser_history.py))
- [x] **Flatten a Multilevel Doubly Linked List** — LeetCode #430 ([`13_lc430_flatten_multilevel_doubly_linked_list.py`](code/doubly_linked_list/13_lc430_flatten_multilevel_doubly_linked_list.py))
- [x] **LRU Cache** — LeetCode #146 ([`14_lc146_lru_cache.py`](code/doubly_linked_list/14_lc146_lru_cache.py))
- [x] **LFU Cache** — LeetCode #460 ([`15_lc460_lfu_cache.py`](code/doubly_linked_list/15_lc460_lfu_cache.py))
