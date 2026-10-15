# 🌳 Topic 5 — Trees

## 🌍 Real-World Hook

> "Your computer file system is a tree — directories branch into sub-directories and files. The HTML DOM rendered by your browser is a tree — tags nest hierarchically. Git commit histories branch into tree nodes. Database indexes (B-Trees) and Machine Learning models (Decision Trees) organize massive state-spaces into logarithmic search hierarchies."

- **File Systems:** Hierarchical folder navigation, permission inheritance, and directory size calculation.
- **Browser DOM & Compilers:** Abstract Syntax Trees (ASTs) parsing source code and HTML into structured trees for rendering and execution.
- **Database B+ Trees:** Logarithmic $\mathcal{O}(\log N)$ disk seeks enabling millions of queries per second over billions of rows.
- **Routing & Networking:** Spanning Tree Protocols (STP) preventing bridge loops and ensuring optimal broadcast routing across networks.

---

## 🎯 Learning Objectives

- [x] Master recursive Depth-First Search (DFS) visit orders: Preorder (NLR), Inorder (LNR), and Postorder (LRN) ([LC #94](code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py)).
- [x] Master iterative Breadth-First Search (BFS) level-order traversal using FIFO queues and frozen level boundaries ([LC #102](code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py)).
- [x] Synthesize bottom-up tree properties: Height, Maximum Depth ([LC #104](code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py)), Diameter, and Balanced Trees with $\mathcal{O}(N)$ sentinel short-circuiting.
- [x] Reconstruct binary trees from dual-traversal arrays (Preorder + Inorder) and implement reversible string codec serialization ([LC #105](code/tree_construction/14_lc105_build_tree_preorder_inorder.py), [LC #297](code/tree_construction/15_lc297_serialize_deserialize_tree.py)).

> **Master Umbrella Cheat Sheet:** [`notes/tree_patterns_master_guide.md`](notes/tree_patterns_master_guide.md)  
> Trees replace linear predecessor/successor chains with non-linear hierarchical branching, delivering $\mathcal{O}(\log N)$ search, insertion, and recursion over 4 core domains.

---

## 📈 Cognitive Difficulty & Pedagogical Progression

Topic 5 sequences problems across 4 distinct domains—from fundamental traversal visit timings to advanced topological reconstruction:

```text
Title: Topic 5 (Trees) Cognitive Progression Across Domains
========================================================================================
Complexity
   ▲
   │                                                     [Domain 4: Construction & Codec]
   │                                                    Rebuilding & String Serialization
   │                                                           (LC #105, LC #297)
   │                                                                  ▲
   │                                [Domain 3: BST Mechanics]         │
   │                              Range Bounding, Search & LCA        │
   │                                    (LC #98, LC #235, LC #236)    │
   │                                            ▲                     │
   │       [Domain 2: Structural Properties]    │                     │
   │       Bottom-Up Synthesis, Height & Diam   │                     │
   │           (LC #104 🟢, LC #543, LC #110)   │                     │
   │                   ▲                        │                     │
   │  [Domain 1: Traversals]                    │                     │
   │  DFS (In/Pre/Post) & BFS Level Queue       │                     │
   │       (LC #94 🟢, LC #102, LC #103)        │                     │
   │            ▲                               │                     │
   └────────────┴───────────────────────────────┴─────────────────────┴─────────────────►
             Phase 1                         Phase 2               Phase 3         Phase 4
           (Traversals)                    (Properties)             (BST)        (Construction)
           Gentle Slope                       Gentle               Moderate          Steep
========================================================================================
```

| Domain | Focus & Mental Model | Status | War Chest Cheat Sheet | Dedicated Notes Folder |
| :--- | :--- | :--- | :--- | :--- |
| **Domain 1: Traversals** | DFS visit timings (NLR, LNR, LRN), BFS FIFO queue | 🟢 Completed Phase 1 (3/3 Solved) | [`notes/tree_traversals.md`](notes/tree_traversals.md) | [`notes/tree_traversals/`](notes/tree_traversals/README.md) |
| **Domain 2: Structural Properties** | Bottom-up divide & conquer, height, diameter, balance | 🟢 Completed Phase 2 (5/5 Solved) | [`notes/tree_properties.md`](notes/tree_properties.md) | [`notes/tree_properties/`](notes/tree_properties/README.md) |
| **Domain 3: BST Mechanics** | Sorted invariant ($L < Root < R$), range bounding, LCA | 🟢 Completed Phase 3 (5/5 Solved) | [`notes/binary_search_tree.md`](notes/binary_search_tree.md) | [`notes/binary_search_tree/`](notes/binary_search_tree/README.md) |
| **Domain 4: Construction & Codec** | Dual-array partitioning, string stream serialization | 🟢 Completed Phase 4 (2/2 Solved) | [`notes/tree_construction.md`](notes/tree_construction.md) | [`notes/tree_construction/`](notes/tree_construction/README.md) |

---

## 🏆 Problem Catalog

| # | Problem | LeetCode ID | Difficulty | Domain | Status | Code Solution File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | **Binary Tree Inorder Traversal** | LC #94 | Easy | Traversals | 🟢 Accepted | [`code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py`](code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py) |
| **02** | **Binary Tree Level Order Traversal** | LC #102 | Medium | Traversals | 🟢 Accepted | [`code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py`](code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py) |
| **03** | **Binary Tree Zigzag Level Order Traversal** | LC #103 | Medium | Traversals | 🟢 Accepted | [`code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py`](code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py) |
| **04** | **Maximum Depth of Binary Tree** | LC #104 | Easy | Properties | 🟢 Accepted | [`code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py`](code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py) |
| **05** | **Invert Binary Tree** | LC #226 | Easy | Properties | 🟢 Accepted | [`code/tree_properties/05_lc226_invert_binary_tree.py`](code/tree_properties/05_lc226_invert_binary_tree.py) |
| **06** | **Diameter of Binary Tree** | LC #543 | Easy | Properties | 🟢 Accepted | [`code/tree_properties/06_lc543_diameter_of_binary_tree.py`](code/tree_properties/06_lc543_diameter_of_binary_tree.py) |
| **07** | **Balanced Binary Tree** | LC #110 | Easy | Properties | 🟢 Accepted | [`code/tree_properties/07_lc110_balanced_binary_tree.py`](code/tree_properties/07_lc110_balanced_binary_tree.py) |
| **08** | **Symmetric Tree** | LC #101 | Easy | Properties | 🟢 Accepted | [`code/tree_properties/08_lc101_symmetric_tree.py`](code/tree_properties/08_lc101_symmetric_tree.py) |
| **09** | **Search in a Binary Search Tree** | LC #700 | Easy | BST | 🟢 Accepted | [`code/binary_search_tree/09_lc700_search_in_bst.py`](code/binary_search_tree/09_lc700_search_in_bst.py) |
| **10** | **Validate Binary Search Tree** | LC #98 | Medium | BST | 🟢 Accepted | [`code/binary_search_tree/10_lc98_validate_binary_search_tree.py`](code/binary_search_tree/10_lc98_validate_binary_search_tree.py) |
| **11** | **Lowest Common Ancestor of a BST** | LC #235 | Medium | BST | 🟢 Accepted | [`code/binary_search_tree/11_lc235_lca_of_bst.py`](code/binary_search_tree/11_lc235_lca_of_bst.py) |
| **12** | **Lowest Common Ancestor of Binary Tree** | LC #236 | Medium | BST | 🟢 Accepted | [`code/binary_search_tree/12_lc236_lca_of_binary_tree.py`](code/binary_search_tree/12_lc236_lca_of_binary_tree.py) |
| **13** | **Kth Smallest Element in a BST** | LC #230 | Medium | BST | 🟢 Accepted | [`code/binary_search_tree/13_lc230_kth_smallest_in_bst.py`](code/binary_search_tree/13_lc230_kth_smallest_in_bst.py) |
| **14** | **Construct Binary Tree from Preorder and Inorder** | LC #105 | Medium | Construction | 🟢 Accepted | [`code/tree_construction/14_lc105_build_tree_preorder_inorder.py`](code/tree_construction/14_lc105_build_tree_preorder_inorder.py) |
| **15** | **Serialize and Deserialize Binary Tree** | LC #297 | Hard | Construction | 🟢 Accepted | [`code/tree_construction/15_lc297_serialize_deserialize_tree.py`](code/tree_construction/15_lc297_serialize_deserialize_tree.py) |

---

## 📂 Granular Directory Architecture

```text
05_trees/
├── code/                              # 🟢 15/15 solved (100% COMPLETE)
│   ├── tree_traversals/               # 01_lc94 (Accepted), 02_lc102 (Accepted), 03_lc103 (Accepted) [3/3 COMPLETE]
│   ├── tree_properties/               # 04_lc104 (Accepted), 05_lc226 (Accepted), 06_lc543 (Accepted), 07_lc110 (Accepted), 08_lc101 (Accepted) [5/5 COMPLETE]
│   ├── binary_search_tree/            # 09_lc700 (Accepted), 10_lc98 (Accepted), 11_lc235 (Accepted), 12_lc236 (Accepted), 13_lc230 (Accepted) [5/5 COMPLETE]
│   └── tree_construction/             # 14_lc105 (Accepted), 15_lc297 (Accepted) [2/2 COMPLETE]
├── notes/
│   ├── tree_patterns_master_guide.md  # Tier 0 Master Umbrella Guide (U1–U8, 30s Decision Tree)
│   ├── tree_traversals.md             # Tier 1 War Chest (Domain 1)
│   ├── tree_traversals/               # Domain 1 Subfolder
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_depth_first_search_dfs.md
│   │   ├── 02_breadth_first_search_bfs.md
│   │   └── 03_zigzag_level_order.md
│   ├── tree_properties.md             # Tier 1 War Chest (Domain 2)
│   ├── tree_properties/               # Domain 2 Subfolder
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_max_depth.md
│   │   ├── 02_invert_binary_tree.md
│   │   ├── 03_diameter_of_binary_tree.md
│   │   ├── 04_balanced_binary_tree.md
│   │   └── 05_symmetric_tree.md
│   ├── binary_search_tree.md          # Tier 1 War Chest (Domain 3)
│   ├── binary_search_tree/            # Domain 3 Subfolder
│   │   ├── README.md                  # Navigation Index & Taxonomy
│   │   ├── 01_search_in_bst.md
│   │   ├── 02_bst_invariants_and_validation.md
│   │   ├── 03_lowest_common_ancestor_lca.md
│   │   └── 04_kth_smallest_in_bst.md
│   ├── tree_construction.md           # Tier 1 War Chest (Domain 4)
│   └── tree_construction/             # Domain 4 Subfolder
│       ├── README.md                  # Navigation Index & Taxonomy
│       ├── 01_reconstruction_from_traversals.md
│       └── 02_serialization_deserialization.md
└── README.md                          # Topic 5 Master Progress & Catalog
```
