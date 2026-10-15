# ⚖️ Variation 4: Balanced Binary Tree (The Sentinel Short-Circuit Pattern)

> **Core Identity:** Validating height equilibrium across all subtrees in a binary tree ($|\text{Height}(\text{left}) - \text{Height}(\text{right})| \le 1$). Solved in optimal $\mathcal{O}(N)$ time using the Sentinel Short-Circuit Pattern, returning the actual scalar height if balanced and `-1` to immediately abort upon finding any local violation.  
> **Master Anchor Problem:** [LeetCode #110 (Balanced Binary Tree)](../../code/tree_properties/07_lc110_balanced_binary_tree.py) 🟢 Accepted.  
> **Related Variations:** [Variation 01: Maximum Depth](01_max_depth.md), [Variation 03: Diameter of Binary Tree](03_diameter_of_binary_tree.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Balanced Binary Tree (LeetCode 110)](https://youtu.be/QfJsau0mT98)** — The optimal $\mathcal{O}(N)$ bottom-up sentinel check avoiding redundant $\mathcal{O}(N^2)$ height calculations.
- 🎥 **[Striver — Check for Balanced Binary Tree](https://youtu.be/Yt50Jfbd8Po)** — Step-by-step call-stack trace showing how `-1` bubbles up from a failing subtree.
- 🎥 **[Abdul Bari — AVL Trees & Balance Factors](https://youtu.be/jDM6_TnYIqE)** — Foundational theory of balance factors ($-1, 0, +1$) and logarithmic height guarantees.

---

## 🌍 1. Physical Metaphor: The Alexander Calder Hanging Mobile

### A. The Kinetic Mobile Sculpture
Imagine an Alexander Calder hanging kinetic mobile sculpture suspended from a high ceiling hook:
* Every tree node is a horizontal wooden crossbar suspended from a central pivot wire.
* From the left and right tips of each crossbar, child crossbars hang down.
* For the sculpture to hang in stable equilibrium without tipping over and crashing, the depth/weight of items hanging from the left end cannot exceed the right end by more than 1 unit ($|\text{left} - \text{right}| \le 1$).
* If even a single tiny sub-branch down near the floor tilts by 2 or more, that joint breaks equilibrium and collapses the entire sculpture!

### B. Production Reality: Database Index Degradation
In production database engines (PostgreSQL, SQLite B-Trees, Linux kernel rbtrees), indexes must stay height-balanced to guarantee $\mathcal{O}(\log N)$ worst-case search, insertion, and deletion. If a tree degrades into an unbalanced shape, searches degrade to $\mathcal{O}(N)$ linked-list traversal, causing query timeouts.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. The Height-Balanced Definition (AVL Invariant):
A binary tree is balanced if and only if for **every node** in the tree:
$$|\text{Height}(\text{node.left}) - \text{Height}(\text{node.right})| \le 1$$
AND the `left` subtree is balanced, AND the `right` subtree is balanced.

### 2. The Naive $\mathcal{O}(N^2)$ Trap vs The $\mathcal{O}(N)$ Sentinel Way:
* **The Naive Way ($\mathcal{O}(N^2)$):**
  Writing `isBalanced(node)` that calls a separate `height(node.left)` and `height(node.right)` function. Because `height()` traverses the entire subtree ($\mathcal{O}(N)$), calling it from every node visits nodes repeatedly, ballooning runtime to $\mathcal{O}(N^2)$ on skewed trees!
* **The Sentinel Way ($\mathcal{O}(N)$):**
  Combine height calculation and balance validation into a single bottom-up postorder pass:
  - If a subtree is balanced, return its true scalar height: $1 + \max(\text{left\_h}, \text{right\_h}) \ge 0$.
  - If a subtree is unbalanced, return the sentinel error code: $\mathbf{-1}$.

### 3. The Short-Circuit Early-Exit Invariant:
If any child subtree returns `-1`, the parent does not need to compute differences, nor does it even need to explore remaining sibling subtrees. It immediately bubbles `-1` upward!

---

## 👁️ 3. Visual Execution Models & State Transition Traces

### A. Balanced vs Unbalanced Tree Execution:
```text
Balanced Tree (Test 1): [3, 9, 20, None, None, 15, 7]
                  [ 3 ]  (left=1, right=2 -> diff=1 <= 1) ===> Returns 3 (>= 0 -> Balanced!)
                 /     \
    (Leaf)    [ 9 ]   [ 20 ] (left=1, right=1 -> diff=0 <= 1) ===> Returns 2
              /   \   /    \
             None None [15] [ 7 ] (Leaves return 1)
```

```text
Unbalanced Tree (Test 2): [1, 2, 2, 3, 3, None, None, 4, 4]
                      [ 1 ]  <--- Receives -1 from left child! Short-circuits!
                     /     \
                  [ 2 ]    [ 2 ]
                 /     \
              [ 3 ]   [ 3 ]
             /     \
          [ 4 ]   [ 4 ]
          
At Node [3]:
├── left child [4] returns height 1
├── right child is None (height 0)
├── diff = |1 - 0| = 1 <= 1 (Balanced! Returns 1 + max(1, 0) = 2)

At Node [2] (Left):
├── left child [3] returns height 2
├── right child is None (height 0)
├── diff = |2 - 0| = 2 > 1  <=== TILT DETECTED!
└── Node [2] immediately returns -1 (SENTINEL ERROR CODE)

At Root [1]:
└── Left child returned -1. Immediately return -1. Done in O(N)!
```

### B. Complete Bottom-Up State Transition Table for Test 2:
| Step | Node Evaluated | Left Child Return | Right Child Return | Balance Check ($|L - R| \le 1$) | Return Value | Action / Notes |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | `Node(4).left` | `None` $\to 0$ | — | $0 \le 1$ | $0$ | Base case |
| **1** | `Node(4)` | $0$ | $0$ | $|0 - 0| = 0 \le 1$ | $1 + \max(0, 0) = \mathbf{1}$ | Leaf is balanced |
| **2** | `Node(3)` | $1$ (from 4) | $0$ (None) | $|1 - 0| = 1 \le 1$ | $1 + \max(1, 0) = \mathbf{2}$ | Balanced crossbar |
| **3** | `Node(2)` (Left) | $2$ (from 3) | $0$ (None) | $|2 - 0| = 2 > 1$ | $\mathbf{-1}$ | **Tilt detected! Sentinel fired.** |
| **4** | `Node(1)` (Root) | $\mathbf{-1}$ (from 2) | *(Skipped!)* | Child is $-1$ | $\mathbf{-1}$ | **Short-circuits immediately!** |
| **Final** | `isBalanced` | — | — | — | **Result: False** | $-1 \ge 0 \implies \text{False}$ |

---

## 🐍 4. Code Implementations

### Paradigm 1: Standard Bottom-Up Sentinel (The Accepted Solution)
```python
class Solution:
    def grab_height_or_blc_check(self, p_node: TreeNode | None) -> int:
        """
        Calculates height while validating balance bottom-up.
        Returns:
            - int >= 0: Subtree is balanced with this scalar height.
            - -1: Subtree is unbalanced.
        """
        if not p_node:
            return 0

        left_height = self.grab_height_or_blc_check(p_node.left)
        right_height = self.grab_height_or_blc_check(p_node.right)

        # Sentinel Check: Bubble up -1 if either child failed
        if any(((left_height == -1), (right_height == -1))):
            return -1

        # Balance Invariant Check
        if abs(left_height - right_height) <= 1:
            return 1 + max(left_height, right_height)
        else:
            return -1

    def isBalanced(self, root: TreeNode | None) -> bool:
        # A tree is balanced iff the helper did not return the -1 sentinel
        return (self.grab_height_or_blc_check(root)) >= 0
```

### Paradigm 2: Optimal Short-Circuit Early-Exit (Skip Right Tree)
```python
class SolutionOptimized:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def check_height(node: TreeNode | None) -> int:
            if not node:
                return 0

            left_h = check_height(node.left)
            # If left is already unbalanced, do NOT visit right subtree!
            if left_h == -1:
                return -1

            right_h = check_height(node.right)
            if right_h == -1:
                return -1

            if abs(left_h - right_h) > 1:
                return -1

            return 1 + max(left_h, right_h)

        return check_height(root) != -1
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During LC #110 Implementation

1. The Boundary Return Check Trap (`> 1` vs `>= 0`):
   - Mistake: Writing `return self.grab_height_or_blc_check(root) > 1`.
   - Why it fails: A helper returns valid heights (0, 1, 2, 3...) when balanced,
     and `-1` ONLY when unbalanced. An empty tree (`None`) has height 0, and a
     single-node tree (`[42]`) has height 1. Both are perfectly balanced! Checking
     `> 1` incorrectly classified both valid boundary trees as `False`!
   - Correct Invariant: Check `result >= 0` (or `result != -1`).

2. The Naive O(N^2) Redundant Height Calculation Trap:
   - Mistake: Calling `isBalanced(node.left)` and `isBalanced(node.right)` while
     also calling `height(node.left)` and `height(node.right)` separately.
   - Why it fails: Traverses the subtrees repeatedly from scratch at each level,
     ballooning time complexity to O(N^2) on skewed trees.
   - Correct Invariant: Combine height calculation and balance validation in a
     single bottom-up postorder pass using the `-1` sentinel.

3. Eager Right Subtree Exploration on Broken Left Subtree:
   - Mistake: Calling `right_height = check(p_node.right)` even when `left_height == -1`.
   - Why it is suboptimal: If a left child already detected an imbalance, no amount
     of exploration in the right child can ever rescue the tree.
   - Correct Invariant: Check `if left_h == -1: return -1` immediately to prune the call tree.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(N)$ where $N$ is the number of nodes in the binary tree. In the worst case (a balanced tree), each node is visited once. On unbalanced trees with early exit, it terminates even faster in $\mathcal{O}(H)$ time!
- **Space Complexity:** $\mathcal{O}(H)$ where $H$ is the height of the tree for recursion stack frames.
  - In a balanced tree, $H = \mathcal{O}(\log N)$.
  - In a degenerate skewed tree, $H = \mathcal{O}(N)$.
- **Auxiliary Space:** $\mathcal{O}(1)$ auxiliary memory beyond the stack.
