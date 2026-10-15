# 📐 Domain 2: Structural Properties & Tree Recursion

> **Domain Objective:** Master bottom-up recursive synthesis and pointer mutations. Learn how to combine subtree dimensions, invert tree references, compute path diameters, and verify balanced symmetry.

---

## 📚 Domain Taxonomy & Variations

| Variation | Core Focus | Invariant & Mechanism | Anchor Milestone |
| :--- | :--- | :--- | :--- |
| **01: Maximum Depth** | Height accumulation, scalar return | Return height to parent via $1 + \max(L, R)$ | **LC #104 🟢 Accepted** |
| **02: Tree Inversion** | Horizontal mirror reflection | In-place atomic pointer swap (`root.l, root.r = root.r, root.l`) | **LC #226 🟢 Accepted** |
| **03: Tree Diameter** | Longest path between any two nodes | Dual responsibility: return height, update global diameter | **LC #543 🟢 Accepted** |
| **04: Balanced Tree** | Subtree height delta, sentinel exit | Sentinel `-1` propagation for balance ($|\Delta H| \le 1$) | **LC #110 🟢 Accepted** |
| **05: Tree Symmetry** | Twin-pointer mirror reflection | Compare outer-to-outer and inner-to-inner pointers | **LC #101 🟢 Accepted** |

---

## 📖 Dedicated Variation Notes

- 📘 **[`01_max_depth.md`](01_max_depth.md):** Bottom-up divide and conquer, height definition, and the 4 execution paradigms.
- 📙 **[`02_invert_binary_tree.md`](02_invert_binary_tree.md):** Inverting trees via pointer swaps, preorder/postorder equivalence, and in-place memory rewiring.
- 🌉 **[`03_diameter_of_binary_tree.md`](03_diameter_of_binary_tree.md):** The Dual Responsibility Pattern, wishbone metaphor, off-root diameter cases, and Python recursion immutability traps.
- ⚖️ **[`04_balanced_binary_tree.md`](04_balanced_binary_tree.md):** Sentinel short-circuiting for balance, Calder kinetic mobile metaphor, and boundary return checks.
- 🪞 **[`05_symmetric_tree.md`](05_symmetric_tree.md):** The Cross-Branch Mirror Reflection Pattern, folding butterfly metaphor, dual-pointer traversal, and the 3-step guard sequence.

---

## 🏆 Problem Milestones

| Problem | LeetCode ID | Difficulty | Status | Code Solution File |
| :--- | :--- | :--- | :--- | :--- |
| **Maximum Depth of Binary Tree** | LC #104 | Easy | 🟢 Accepted | [`code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py`](../../code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py) |
| **Invert Binary Tree** | LC #226 | Easy | 🟢 Accepted | [`code/tree_properties/05_lc226_invert_binary_tree.py`](../../code/tree_properties/05_lc226_invert_binary_tree.py) |
| **Diameter of Binary Tree** | LC #543 | Easy | 🟢 Accepted | [`code/tree_properties/06_lc543_diameter_of_binary_tree.py`](../../code/tree_properties/06_lc543_diameter_of_binary_tree.py) |
| **Balanced Binary Tree** | LC #110 | Easy | 🟢 Accepted | [`code/tree_properties/07_lc110_balanced_binary_tree.py`](../../code/tree_properties/07_lc110_balanced_binary_tree.py) |
| **Symmetric Tree** | LC #101 | Easy | 🟢 Accepted | [`code/tree_properties/08_lc101_symmetric_tree.py`](../../code/tree_properties/08_lc101_symmetric_tree.py) |
