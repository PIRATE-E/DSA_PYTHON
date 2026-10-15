# 👨‍👩‍👧 Variation 3: Lowest Common Ancestor (LCA) — BST vs General Binary Tree

> **Core Identity:** Finding the lowest (deepest) node in a tree that has both target nodes $p$ and $q$ as descendants. In a BST, it is solved via **Top-Down River Fork Divergence** ($p \le \text{curr} \le q$) in $\mathcal{O}(H)$ time and strict $\mathcal{O}(1)$ auxiliary space. In a General Binary Tree, it requires **Bottom-Up Postorder Dual-Flag Bubble-Up** in $\mathcal{O}(N)$ time and $\mathcal{O}(H)$ space.  
> **Master Anchor Problems:** [LeetCode #235 (Lowest Common Ancestor of a BST)](../../code/binary_search_tree/11_lc235_lca_of_bst.py) 🟢 Accepted, [LeetCode #236 (Lowest Common Ancestor of a Binary Tree)](../../code/binary_search_tree/12_lc236_lca_of_binary_tree.py) 🟢 Accepted.  
> **Related Variations:** [Variation 01: Search in a BST](01_search_in_bst.md), [Variation 02: Validate BST](02_bst_invariants_and_validation.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Lowest Common Ancestor of a BST (LeetCode 235)](https://youtu.be/gs2LMfuOR9k)** — Visual proof of how BST ordering makes LCA an optimal O(H) pointer walk without backtracking.
- 🎥 **[NeetCode — Lowest Common Ancestor of a Binary Tree (LeetCode 236)](https://youtu.be/WO17CiezPT4)** — Postorder recursive bubble-up logic for unordered binary trees.
- 🎥 **[Abdul Bari — Lowest Common Ancestor](https://youtu.be/13m9ZCB8gjw)** — Theoretical definition and divergence point proofs.

---

## 🌍 1. Physical Metaphors: The River Fork vs The Mountain Search Teams

### A. BST LCA: The River Fork & Canoe Travelers
Two canoeists, $p$ and $q$, paddle downstream through a river archipelago:
* At every island fork, a numerical signpost indicates `curr.val`.
* All river channels $< \text{curr.val}$ flow down the **Left Channel**. All channels $> \text{curr.val}$ flow down the **Right Channel**.
* If both travelers have destination numbers smaller than `curr.val`, they paddle down the **Left Channel together**.
* If both travelers have destination numbers larger than `curr.val`, they paddle down the **Right Channel together**.
* The **exact island where they must take separate channels** (or where one traveler steps onto their destination island) is their **Lowest Common Ancestor**! Once they split, the river channels never rejoin.

```text
Title: The River Fork Divergence Invariant in a BST

                           [ 6 ]  ◄── Root Signpost: Targets p=3, q=5
                          /     \     Both 3 and 5 are < 6! Steer Left!
            (Steer Left) [ 2 ]   [ 8 ]
                        /     \
                      [ 0 ]   [ 4 ] ◄── Island 4: 3 < 4 (Left) and 5 > 4 (Right)
                             /     \    DIVERGENCE POINT REACHED!
                           [ 3 ]   [ 5 ] ──► LCA IS 4!
                            (p)     (q)
```

### B. General Binary Tree LCA: The Search Helicopter & Two Radio Teams
In an unordered binary tree, there are no numerical signposts:
* Two search teams are sent into the wilderness looking for lost hikers $p$ and $q$.
* The left valley team radios: *"Found $p$!"*
* The right valley team radios: *"Found $q$!"*
* The camp where both radio transmissions converge is the **Lowest Common Ancestor**.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. The River Fork Divergence Law (BST LCA):
Starting at `root`, examine `curr`:
* **Both Left:** $p\text{.val} < \text{curr.val}$ **and** $q\text{.val} < \text{curr.val}$ $\implies$ both nodes lie in the left subtree. Advance `curr = curr.left`.
* **Both Right:** $p\text{.val} > \text{curr.val}$ **and** $q\text{.val} > \text{curr.val}$ $\implies$ both nodes lie in the right subtree. Advance `curr = curr.right`.
* **Divergence (Split Point):** Otherwise, $p$ and $q$ split across `curr` ($\min(p, q) \le \text{curr.val} \le \max(p, q)$), or $\text{curr}$ equals $p$ or $q$. **`curr` IS the Lowest Common Ancestor!**

### 2. The Self-Ancestor Rule:
By definition, a node is considered a descendant of itself:
* If $p$ is the direct parent or ancestor of $q$, then at `curr = p`, the condition $p < \text{curr}$ and $p > \text{curr}$ are both `False`.
* The divergence check triggers immediately, correctly returning $p$.

### 3. Traversal Classification (Preorder vs Postorder):
* **BST LCA is Top-Down Preorder / Tail-Recursive:** Decision work is made at `curr` *before* descending. You only ever explore a single branch, so you never wait for child return values.
* **General Tree LCA is Bottom-Up Postorder:** You must search both children *first*, and only when both children return non-null do you declare `curr` the LCA.

---

## 👁️ 3. Visual Execution Models & Benchmark Traces

### State Transition Benchmark Trace Matrix

| Scenario | Input BST | Targets $(p, q)$ | Decision Steps Taken | Split Condition Triggered | Final LCA |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Case 1: Root Split** | `[6, 2, 8, 0, 4, 7, 9, ...]` | $p=2, q=8$ | At Root 6: $2 < 6 < 8$ | Direct divergence at root | `6` |
| **Case 2: Self-Ancestor** | `[6, 2, 8, 0, 4, 7, 9, ...]` | $p=2, q=4$ | Root 6 $\rightarrow$ Node 2 | $p == \text{curr}$ ($2 == 2$) | `2` |
| **Case 3: Deep Subtree Split** | `[6, 2, 8, 0, 4, 7, 9, ...]` | $p=3, q=5$ | 6 (Left) $\rightarrow$ 2 (Right) $\rightarrow$ 4 | $3 < 4 < 5$ at Node 4 | `4` |
| **Case 4: Minimal Two-Node** | `[2, 1]` | $p=2, q=1$ | At Root 2: $p == \text{curr}$ | Self-ancestor at root | `2` |
| **Case 5: Skewed Degenerate** | `[1, N, 2, N, 3, N, 4]` | $p=2, q=4$ | 1 (Right) $\rightarrow$ Node 2 | $p == \text{curr}$ at Node 2 | `2` |

---

## 🐍 4. Code Implementations

### Paradigm 1: Optimal Iterative Pointer Walk (Strict $\mathcal{O}(1)$ Space)
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        curr = root
        while curr:
            # Both destinations lie strictly in the left subtree
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # Both destinations lie strictly in the right subtree
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # Divergence point or self-ancestor reached!
            else:
                return curr
        return root
```

### Paradigm 2: Top-Down Tail-Recursive Traversal (The Accepted Learner Solution)
```python
class SolutionRecursive:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        def find_split(curr: TreeNode | None) -> TreeNode | None:
            if not curr:
                return None
            if p.val < curr.val and q.val < curr.val:
                return find_split(curr.left)
            if p.val > curr.val and q.val > curr.val:
                return find_split(curr.right)
            return curr

        return find_split(root)
```

### Paradigm 3: General Binary Tree Bottom-Up Postorder (LeetCode #236 Accepted Solution)
```python
class SolutionGeneralTree:
    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode | None:
        if not root or root == p or root == q:
            return root

        # Postorder: Explore both subtrees completely
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Both subtrees found a target -> root is the LCA!
        if left and right:
            return root

        return left if left else right
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During BST LCA Practice

1. The Traversal Classification Trap (Calling Single-Branch Steering "Postorder"):
   - Mistake: Naming the recursive helper `post_order` because it returns the LCA at the end.
   - Why it fails: In Postorder (LRN), you visit both children first and combine their returns.
     In BST LCA, you inspect `curr.val` FIRST (Node) and only step into ONE branch.
   - Correct Invariant: BST LCA is a Top-Down Preorder / Tail-Recursive walk.

2. Overlooking the Self-Ancestor Edge Case:
   - Mistake: Thinking $p$ and $q$ must diverge into two separate non-null children.
   - Why it fails: If $p$ is the direct parent of $q$, the split condition triggers at $p$ itself!
   - Correct Invariant: When `curr == p`, $p < \text{curr}$ and $p > \text{curr}$ are both False,
     which gracefully triggers the `else` block to return `curr`.

3. The Tuple Overhead Fallacy (`all(...)` vs Boolean `and`):
   - Mistake: Writing `if all((p.val < curr.val, q.val < curr.val)):`.
   - Why it is suboptimal: `all((...))` creates a tuple object in memory and evaluates both
     conditions eagerly.
   - Correct Invariant: Use Python's native short-circuiting boolean operator:
     `if p.val < curr.val and q.val < curr.val:`.

4. Treating General Binary Trees as BSTs:
   - Mistake: Attempting to use `<` and `>` comparisons in LeetCode #236.
   - Why it fails: Unordered binary trees have no ordering guarantees. You must use bottom-up
     flag bubble-up (Paradigm 3).

5. Object Identity vs Value Comparison in General Trees (LC #236):
   - Observation: Checking `p.val == curr.val` succeeds when node values are guaranteed unique,
     but comparing node references directly (`curr == p or curr == q`) is faster, avoids attribute lookups,
     and adheres strictly to pointer identity principles across all tree topologies.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(H)$ where $H$ is the height of the tree.
  - Balanced Tree: $H = \mathcal{O}(\log N)$. For $N = 100,000$, resolves in $\approx 17$ steps!
  - Skewed Tree: $H = \mathcal{O}(N)$ worst-case.
- **Space Complexity:**
  - **Iterative Approach:** Strict $\mathcal{O}(1)$ auxiliary space. Zero call stack frames.
  - **Recursive Approach:** $\mathcal{O}(H)$ auxiliary space for recursive stack frames.
