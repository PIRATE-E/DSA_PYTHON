# 🏗️ Tree Construction & Serialization War Chest

> **Primary Objective:** Master tree reconstruction from traversal arrays (Preorder + Inorder, Postorder + Inorder) using hash map index lookups, and reversible binary tree serialization/deserialization over text streams.

---

## 🧠 1. Core Mental Paradigm: Tree Reconstruction & Codec

A single traversal sequence cannot uniquely identify a binary tree. However, combining two traversals (where one is **Inorder**) allows exact topological reconstruction:

* **Preorder + Inorder:**
  * **Preorder:** The first element is ALWAYS the root of the current subtree.
  * **Inorder:** The root splits the array into `Left Subtree Elements` (to the left of root) and `Right Subtree Elements` (to the right of root).
  * Using a **Hash Map** (`{val: index}`) allows $\mathcal{O}(1)$ partition lookups instead of $\mathcal{O}(N)$ linear searches.
* **Serialization / Deserialization (Codec):**
  * Converting a memory tree into a flat string format (e.g. `"1,2,null,null,3,4,null,null,5,null,null"`) using Preorder DFS or Level-Order BFS.
  * Preserving `null` markers ensures the structure can be decoded unambiguously.

---

## 🧭 2. Construction & Serialization Matrix

| Problem | Traversals Used | Key Mechanism | Canonical LeetCode |
| :--- | :--- | :--- | :--- |
| **Build Tree from Preorder & Inorder** | Preorder + Inorder | Preorder picks root; Inorder partitions subtrees | LC #105 🟢 Accepted |
| **Build Tree from Inorder & Postorder** | Inorder + Postorder | Postorder picks root from the end | LC #106 ⏳ Planned |
| **Serialize and Deserialize Binary Tree** | Preorder / BFS with Null Markers | String delimiters + queue reconstruction | LC #297 ⏳ Planned |

---

## 👁️ 3. Visual Execution Models

```text
Title: Preorder + Inorder Tree Reconstruction Partitioning

Preorder: [ 3,   9,   20, 15, 7 ]  ──► Root is 3!
Inorder:  [ 9, | 3 |  15, 20, 7 ]
            ▲          ▲
            │          └─ Right Subtree Elements (size 3)
            └─ Left Subtree Elements (size 1)
```

---

## ⚡ 4. Code Blueprints

### A. Construct Binary Tree from Preorder and Inorder (LC #105)
```python
def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    inorder_map = {val: idx for idx, val in enumerate(inorder)}
    pre_idx = 0

    def helper(left_in: int, right_in: int) -> TreeNode | None:
        nonlocal pre_idx
        if left_in > right_in:
            return None
        root_val = preorder[pre_idx]
        pre_idx += 1
        root = TreeNode(root_val)
        mid = inorder_map[root_val]

        # Crucial: Left child MUST be built before right child for Preorder!
        root.left = helper(left_in, mid - 1)
        root.right = helper(mid + 1, right_in)
        return root

    return helper(0, len(inorder) - 1)
```

---

## ⚠️ 5. Trap Archive

1. **Slicing Arrays in Reconstruction:** Writing `helper(preorder[1:mid+1], inorder[:mid])` copies arrays at each recursive step, causing time complexity to balloon to $\mathcal{O}(N^2)$ and creating memory leaks. Always use index pointers (`left_in`, `right_in`) and a pre-built hash map.
2. **Reconstruction Child Order Desync:** When building from **Preorder**, build `left` before `right`. When building from **Postorder**, popping from the end requires building `right` before `left`!
3. **Array Adjacency vs Parent-Child Links:** `inorder[root_idx ± 1]` is not the child. Preorder dictates which node is created next; Inorder only defines the boundary window.

---

## 📚 6. Problem Library & Mastery Tracker

| Problem | LeetCode ID | Difficulty | Status | Solution Path |
| :--- | :--- | :--- | :--- | :--- |
| **Construct Binary Tree from Preorder and Inorder** | LC #105 | Medium | 🟢 Accepted | [`code/tree_construction/14_lc105_build_tree_preorder_inorder.py`](../code/tree_construction/14_lc105_build_tree_preorder_inorder.py) |
| **Serialize and Deserialize Binary Tree** | LC #297 | Hard | 🟢 Accepted | [`code/tree_construction/15_lc297_serialize_deserialize_tree.py`](../code/tree_construction/15_lc297_serialize_deserialize_tree.py) |
