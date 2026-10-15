# 🌲 Domain 3: Binary Search Tree (BST) Mechanics

> **Domain Objective:** Master the ordered invariant ($L < Root < R$). Harness binary search branch pruning, range-bounded tree validation, and Lowest Common Ancestor (LCA) algorithms.

---

## 📚 Domain Taxonomy & Variations

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Search in a BST** | Branch Elimination & Pointer Walk | $L < Root < R$; Prune 50% search space per step | **LC #700 🟢 Accepted** |
| **02: BST Validation & Monotonicity**| Range Bounding & Inorder Order | `lower < val < upper`; Inorder traversal strictly ascends | **LC #98 🟢 Accepted**, **LC #230 🟢 Accepted** |
| **03: Lowest Common Ancestor (LCA)**| Convergence & Divergence Point | BST split value; General Tree bottom-up dual-flag bubbling | **LC #235 🟢 Accepted**, **LC #236 🟢 Accepted** |

---

## 📖 Dedicated Variation Notes

- 🔍 **[`01_search_in_bst.md`](01_search_in_bst.md):** The Highway Fork signpost metaphor, iterative $\mathcal{O}(1)$ pointer walk, and branch elimination.
- 📘 **[`02_bst_invariants_and_validation.md`](02_bst_invariants_and_validation.md):** The range-bounding invariant, global ancestral limits, and the inorder sorting theorem.
- 📗 **[`03_lowest_common_ancestor_lca.md`](03_lowest_common_ancestor_lca.md):** Comparing LCA in BSTs (split point) vs general Binary Trees (divide-and-conquer flag return).
- 📙 **[`04_kth_smallest_in_bst.md`](04_kth_smallest_in_bst.md):** The Deli Counter Ticket Dispenser & Odometer metaphor, Inorder Monotonicity proof, early-stopped recursive traversal, and iterative left-spine stack walk.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Difficulty | Status | Code Solution File |
| :--- | :--- | :--- | :--- | :--- |
| **Search in a Binary Search Tree** | LC #700 | Easy | 🟢 Accepted | [`code/binary_search_tree/09_lc700_search_in_bst.py`](../../code/binary_search_tree/09_lc700_search_in_bst.py) |
| **Validate Binary Search Tree** | LC #98 | Medium | 🟢 Accepted | [`code/binary_search_tree/10_lc98_validate_binary_search_tree.py`](../../code/binary_search_tree/10_lc98_validate_binary_search_tree.py) |
| **Lowest Common Ancestor of a BST** | LC #235 | Medium | 🟢 Accepted | [`code/binary_search_tree/11_lc235_lca_of_bst.py`](../../code/binary_search_tree/11_lc235_lca_of_bst.py) |
| **Lowest Common Ancestor of Binary Tree** | LC #236 | Medium | 🟢 Accepted | [`code/binary_search_tree/12_lc236_lca_of_binary_tree.py`](../../code/binary_search_tree/12_lc236_lca_of_binary_tree.py) |
| **Kth Smallest Element in a BST** | LC #230 | Medium | 🟢 Accepted | [`code/binary_search_tree/13_lc230_kth_smallest_in_bst.py`](../../code/binary_search_tree/13_lc230_kth_smallest_in_bst.py) |
