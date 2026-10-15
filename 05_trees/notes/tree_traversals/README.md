# 🧭 Domain 1: Binary Tree Traversals

> **Domain Objective:** Master the traversal engine of binary trees. Gain complete fluency in recursive and iterative DFS (Preorder, Inorder, Postorder) and Level-Order BFS.

---

## 📚 Domain Taxonomy & Variations

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Depth-First Search (DFS)** | Preorder, Inorder, Postorder | LIFO Call Stack; NLR, LNR, LRN visit timings | **LC #94 🟢 Accepted, LC #144 ⏳, LC #145 ⏳** |
| **02: Breadth-First Search (BFS)**| Level-Order Horizontal Sweep | FIFO Queue; `level_size = len(queue)` boundary snapshot | **LC #102 🟢 Accepted** |
| **03: Zigzag Level Order (BFS)** | Alternating Serpentine Sweep | Output value inversion; sacred FIFO queue invariant | **LC #103 🟢 Accepted** |

---

## 📖 Dedicated Variation Notes

- 📘 **[`01_depth_first_search_dfs.md`](01_depth_first_search_dfs.md):** Deep-dive into NLR, LNR, LRN visit points, recursive call frames, and explicit stack iterations.
- 📗 **[`02_breadth_first_search_bfs.md`](02_breadth_first_search_bfs.md):** Level-by-level breadth processing using double-ended queues, FIFO conveyor-belt invariants, and tree view projections.
- ⚡ **[`03_zigzag_level_order.md`](03_zigzag_level_order.md):** The Alternating Serpentine Wavefront, Zamboni metaphor, per-level toggle state machines, and output disentanglement.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Difficulty | Status | Code Solution File |
| :--- | :--- | :--- | :--- | :--- |
| **Binary Tree Inorder Traversal** | LC #94 | Easy | 🟢 Accepted | [`code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py`](../../code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py) |
| **Binary Tree Level Order Traversal** | LC #102 | Medium | 🟢 Accepted | [`code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py`](../../code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py) |
| **Binary Tree Zigzag Level Order** | LC #103 | Medium | 🟢 Accepted | [`code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py`](../../code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py) |
