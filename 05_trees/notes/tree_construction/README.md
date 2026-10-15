# 🏗️ Domain 4: Tree Construction & Serialization

> **Domain Objective:** Reconstructing hierarchical trees from 1D flat sequences: dual-traversal partition reconstruction (Preorder/Postorder + Inorder) and reversible string codec serialization.

---

## 📚 Domain Taxonomy & Variations

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Reconstruction from Traversals** | Dual-Array Partitioning | Inorder hash map index partition; recursive index bounds | **LC #105 🟢 Accepted**, LC #106 ⏳ |
| **02: Serialization & Deserialization**| Stream Codec & Reversibility | Delimiter encoding with null preservation; token queue decoding | **LC #297 🟢 Accepted** |

---

## 📖 Dedicated Variation Notes

- 📘 **[`01_reconstruction_from_traversals.md`](01_reconstruction_from_traversals.md):** The Inorder splitting theorem, hash map index lookup optimization, and index-pointer recursion.
- 📗 **[`02_serialization_deserialization.md`](02_serialization_deserialization.md):** Tree encoding via preorder/BFS strings, null sentinel preservation, and stateful decoder iterators.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Difficulty | Status | Code Solution File |
| :--- | :--- | :--- | :--- | :--- |
| **Construct Binary Tree from Preorder and Inorder Traversal** | LC #105 | Medium | 🟢 Accepted | [`code/tree_construction/14_lc105_build_tree_preorder_inorder.py`](../../code/tree_construction/14_lc105_build_tree_preorder_inorder.py) |
| **Serialize and Deserialize Binary Tree** | LC #297 | Hard | 🟢 Accepted | [`code/tree_construction/15_lc297_serialize_deserialize_tree.py`](../../code/tree_construction/15_lc297_serialize_deserialize_tree.py) |
