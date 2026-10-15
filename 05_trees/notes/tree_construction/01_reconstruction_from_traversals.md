# 🔨 Variation 1: Tree Reconstruction from Traversals

> **Core Identity:** Rebuilding a 2D hierarchical tree topology from two 1D traversal sequences. Preorder/Postorder pinpoints subtree roots, while Inorder partitions nodes into left and right subtrees.  
> **Master Anchor Problems:** [LeetCode #105 (Construct Binary Tree from Preorder and Inorder Traversal)](../../code/tree_construction/14_lc105_build_tree_preorder_inorder.py) 🟢 Accepted, LeetCode #106 (Construct Binary Tree from Inorder and Postorder Traversal) ⏳ Planned.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Construct Binary Tree from Preorder and Inorder Traversal (LeetCode 105)](https://youtu.be/ihj4IQGZ2uc)** — Step-by-step partition visualization and hash map index acceleration.
- 🎥 **[Striver — Construct Binary Tree from Inorder and Preorder](https://youtu.be/aZNaLr964g0)** — Mathematical boundary calculations for left/right subtrees.

---

## 🌍 1. Physical Metaphor: The IKEA Flat-Pack Assembly Blueprint
Imagine opening an IKEA flat-pack furniture box:
* One slip lists the parts in order of unboxing (**Preorder Sequence**). The first piece you pull out is the main tabletop (**Root**).
* The second diagram shows how parts connect horizontally from left to right (**Inorder Sequence**).
* Locating the tabletop on the horizontal diagram reveals all parts to its left must attach to the Left Leg, and all parts to its right must attach to the Right Leg.

---

## ⚡ 2. The Core Algorithmic Invariants

1. **Root Identification Invariant:**
   * In **Preorder**: The root of the current subtree is always the FIRST element (`preorder[pre_idx]`).
   * In **Postorder**: The root of the current subtree is always the LAST element (`postorder[post_idx]`).
2. **Subtree Partitioning Invariant:**
   Finding `root_val` at index `mid` in `inorder`:
   * Elements from `left_in` to `mid - 1` belong strictly to the **Left Subtree**.
   * Elements from `mid + 1` to `right_in` belong strictly to the **Right Subtree**.
3. **$\mathcal{O}(1)$ Hash Map Acceleration:**
   Pre-building `inorder_map = {val: i for i, val in enumerate(inorder)}` drops partition lookup time from $\mathcal{O}(N)$ to $\mathcal{O}(1)$, achieving overall $\mathcal{O}(N)$ construction time.

---

## 👁️ 3. Visual Execution Models

```text
Title: Partitioning Preorder + Inorder Arrays

Preorder: [ 3,   9,   20, 15, 7 ]
            ▲
            └─ Root is 3!

Inorder:  [ 9, | 3 | 15, 20, 7 ]
          └──┘   ▲   └─────────┘
            │    │        └─ Right Subtree (3 elements)
            │    └─ Mid (Root)
            └─ Left Subtree (1 element)
```

```

---

## 🐍 4. Code Implementations

### Paradigm 1: Preorder + Inorder with Sequential Cursor & Inorder Windows (LC #105 Accepted)
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_dict = {val: idx for idx, val in enumerate(inorder)}
        pre_idx = 0

        def construct(in_start: int, in_end: int) -> TreeNode | None:
            nonlocal pre_idx
            # Base Case: Window has collapsed (no nodes remain in subtree)
            if in_start > in_end:
                return None

            # 1. Root is consumed from preorder in chronological order
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(val=root_val)

            # 2. Slice inorder candidates around the root
            mid_idx = inorder_dict[root_val]

            # 3. Recursively construct left then right subtree
            root.left = construct(in_start, mid_idx - 1)
            root.right = construct(mid_idx + 1, in_end)

            return root

        return construct(0, len(inorder) - 1)
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Tree Reconstruction Practice

1. Array Slicing Memory & Time Explosion:
   - Mistake: Writing `root.left = buildTree(preorder[1:mid+1], inorder[:mid])`.
   - Why it fails: Python list slicing creates full memory copies of subarrays, ballooning execution time to O(N^2) and causing Memory Limit Exceeded on large trees.
   - Correct Invariant: Use index pointers (`in_start, in_end`) with a global/nonlocal `pre_idx` pointer and pre-hashed lookup.

2. Misordering Child Construction in Postorder:
   - Mistake: Building `root.left` before `root.right` when reconstructing from Postorder + Inorder.
   - Why it fails: In Postorder, traversing backwards from the end visits Root -> Right -> Left.
   - Correct Invariant: When building from Postorder backwards, construct `root.right` FIRST, then `root.left`!

3. The "Array Adjacency vs Tree Hierarchy" Fallacy:
   - Mistake: Assuming `inorder[root_inx - 1]` is the left child and `inorder[root_inx + 1]` is the right child.
   - Why it fails: Inorder represents a 1D horizontal projection, NOT parent-child links. A neighbor in `inorder` is often a descendant or ancestor.
   - Correct Invariant: Preorder dictates which node is created next; Inorder only defines the boundary window.

4. Static Subtree Window Leaks:
   - Mistake: Hardcoding boundaries as `0` and `len(inorder) - 1` across recursive calls.
   - Why it fails: Leaks nodes across subtree boundaries and prevents windows from collapsing, causing infinite recursion.
   - Correct Invariant: Left window shrinks to `[in_start, mid_idx - 1]`; right window shrinks to `[mid_idx + 1, in_end]`.

5. Preorder Cursor Stagnation:
   - Mistake: Reading `preorder[0]` once without advancing a pointer.
   - Why it fails: Every single node in the tree is an unboxed root from `preorder`.
   - Correct Invariant: Advance `pre_idx += 1` each time a `TreeNode` is instantiated.
```
