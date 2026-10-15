# 🌲 Binary Search Tree (BST) War Chest — Search, Validation, Insertion & LCA

> **Primary Objective:** Master the ordered invariant of Binary Search Trees: $L < Root < R$. Gain complete fluency in binary search tree pruning, range-bounded validation, and Lowest Common Ancestor (LCA) resolution.

---

## 🧠 1. Core Mental Paradigm: The Sorted Invariant

A Binary Search Tree is a binary tree where **every node maintains a total ordering**:

$$\forall x \in \text{Left Subtree}, \quad x\text{.val} < \text{Root}\text{.val}$$
$$\forall y \in \text{Right Subtree}, \quad y\text{.val} > \text{Root}\text{.val}$$

* **The Binary Search Power:**
  * At any node, you can compare `target` with `node.val`.
  * If `target < node.val`: the target CANNOT exist in the right subtree! Prune half the tree!
  * If `target > node.val`: prune the left subtree!
  * Delivers $\mathcal{O}(\log N)$ search, insertion, and deletion under balanced conditions.
* **The Inorder Guarantee:**
  * An Inorder Traversal (`Left ──► Node ──► Right`) of ANY valid BST produces a **strictly increasing sorted array**.

---

## 🧭 2. BST Mechanics Matrix

| Problem / Operation | Core Invariant | Search Direction | Canonical LeetCode |
| :--- | :--- | :--- | :--- |
| **Search in BST** | If target < val go left, else right | Prune 50% per step | LC #700 🟢 Accepted |
| **Validate BST** | Node must stay within `(lower, upper)` range | Pass range down from parent | LC #98 🟢 Accepted |
| **LCA in BST** | First node where split occurs: $p \le \text{node} \le q$ | Follow both $p$ and $q$ together | LC #235 🟢 Accepted |
| **LCA in Binary Tree** | Postorder dual-target flag bubble-up | Bottom-up return non-null | LC #236 🟢 Accepted |
| **Kth Smallest in BST** | Inorder traversal visits the $K$-th element | Counter decrement on Inorder | LC #230 🟢 Accepted |

---

## 👁️ 3. Visual Execution Models

```text
Title: BST Validation Range Bounding & Pruning

                         [ 10 ]  Bounds: (-∞, +∞)
                        /      \
      Bounds: (-∞, 10) [ 5 ]   [ 15 ]  Bounds: (10, +∞)
                      /    \
        Bounds: (-∞, 5)   Bounds: (5, 10)  ◄── Right child of 5 MUST be < 10!
```

---

## ⚡ 4. Code Blueprints

### A. Search in a BST (LC #700 — Iterative Pointer Walk)
```python
def search_bst(root: TreeNode | None, val: int) -> TreeNode | None:
    curr = root
    while curr:
        if val == curr.val:
            return curr
        elif val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None
```

### B. Validate BST (LC #98 — Range Propagation)
```python
def is_valid_bst(root: TreeNode | None) -> bool:
    def validate(node, lower=float("-inf"), upper=float("inf")):
        if not node:
            return True
        if not (lower < node.val < upper):
            return False
        # Left child must be < node.val (new upper bound)
        # Right child must be > node.val (new lower bound)
        return validate(node.left, lower, node.val) and validate(node.right, node.val, upper)
    return validate(root)
```

### C. Lowest Common Ancestor in BST (LC #235)
```python
def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    curr = root
    while curr:
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left   # Both nodes are in the left subtree
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right  # Both nodes are in the right subtree
        else:
            return curr        # Split point! curr is the LCA.
    return root
```

### D. Kth Smallest Element in a BST (LC #230 — Inorder Early Termination)
```python
def kth_smallest(root: TreeNode | None, k: int) -> int:
    res = 0
    def inorder(node: TreeNode | None) -> None:
        nonlocal k, res
        if not node or k <= 0:
            return
        inorder(node.left)
        k -= 1
        if k == 0:
            res = node.val
            return
        inorder(node.right)
    inorder(root)
    return res
```

### E. Lowest Common Ancestor in General Binary Tree (LC #236 — Postorder Divide & Conquer)
```python
def lowest_common_ancestor_binary_tree(
    root: TreeNode | None, p: TreeNode, q: TreeNode
) -> TreeNode | None:
    if not root or root == p or root == q:
        return root

    left = lowest_common_ancestor_binary_tree(root.left, p, q)
    right = lowest_common_ancestor_binary_tree(root.right, p, q)

    if left and right:
        return root

    return left if left else right
```

---

## ⚠️ 5. Trap Archive

1. **The Local-Only BST Validation Trap:** Only checking `node.left.val < node.val < node.right.val`. Validating only immediate children misses deep ancestors violations. Always pass down global `(lower, upper)` bounds.
2. **LCA in General Binary Tree vs BST:** In a general binary tree, you cannot use `<` or `>` comparisons! You must use bottom-up postorder dual-bubbling (LC #236).
3. **The Exhaustive DFS Fallacy in BST Search:** Recursively searching both branches (`search(left) or search(right)`). Always compare `val` to prune exactly 50% of the remaining tree per step.
4. **The Unbounded Inorder Overshoot Trap (Kth Smallest):** Traversing remaining subtrees after reaching the $k$-th element, or decrementing $k$ outside the node visit step. Always decrement $k$ during node visit and prune via `if not node or k <= 0: return`.

---

## 📚 6. Problem Library & Mastery Tracker

| Problem | LeetCode ID | Difficulty | Status | Solution Path |
| :--- | :--- | :--- | :--- | :--- |
| **Search in a Binary Search Tree** | LC #700 | Easy | 🟢 Accepted | [`code/binary_search_tree/09_lc700_search_in_bst.py`](../code/binary_search_tree/09_lc700_search_in_bst.py) |
| **Validate Binary Search Tree** | LC #98 | Medium | 🟢 Accepted | [`code/binary_search_tree/10_lc98_validate_binary_search_tree.py`](../code/binary_search_tree/10_lc98_validate_binary_search_tree.py) |
| **Lowest Common Ancestor of a BST** | LC #235 | Medium | 🟢 Accepted | [`code/binary_search_tree/11_lc235_lca_of_bst.py`](../code/binary_search_tree/11_lc235_lca_of_bst.py) |
| **Lowest Common Ancestor of Binary Tree** | LC #236 | Medium | 🟢 Accepted | [`code/binary_search_tree/12_lc236_lca_of_binary_tree.py`](../code/binary_search_tree/12_lc236_lca_of_binary_tree.py) |
| **Kth Smallest Element in a BST** | LC #230 | Medium | 🟢 Accepted | [`code/binary_search_tree/13_lc230_kth_smallest_in_bst.py`](../code/binary_search_tree/13_lc230_kth_smallest_in_bst.py) |
