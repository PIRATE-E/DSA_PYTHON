# 🪞 Variation 2: Tree Inversion & Mirror Reflection (In-Place Pointer Mutation)

> **Core Identity:** Horizontally reflecting a hierarchical tree by swapping left and right child pointers at every internal node in memory. Explores the equivalence between Top-Down Preorder and Bottom-Up Postorder pointer mutations.  
> **Master Anchor Problem:** [LeetCode #226 (Invert Binary Tree)](../../code/tree_properties/05_lc226_invert_binary_tree.py) 🟢 Accepted.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Invert Binary Tree (LeetCode 226)](https://youtu.be/OnSn2XEQ4MY)** — Visual walk-through of recursive and iterative BFS tree inversion.
- 🎥 **[Striver — Invert Binary Tree / Mirror of Tree](https://youtu.be/fKg2pe41Fkc)** — Step-by-step pointer swapping mechanics and boundary edge cases.
- 🎥 **[Abdul Bari — Binary Tree Operations & Pointer Rewiring](https://youtu.be/4_UFgu8q9jM)** — Memory layout of node pointer mutations.

---

## 🌍 1. Physical Metaphor: The Looking Glass (Mirror Reflection)

### A. The Mirror Reflection
Imagine holding a branched decorative mobile sculpture up to a vertical looking glass:
* The root node at the top stays centered in place.
* The branch extending to your left reflects onto the right side in the mirror.
* The branch extending to your right reflects onto the left side.
* Crucially, every subordinate sub-branch hanging off those main limbs also flips its own left and right wings!
* If you flip every single fork horizontally, the entire mobile sculpture transforms into its perfect mirror image.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. The Atomic Pointer Swap Invariant:
In Python, swapping two node references requires no temporary variable when using tuple packing/unpacking:
$$\text{node.left}, \text{node.right} = \text{node.right}, \text{node.left}$$
Python evaluates the right-hand side first (packing the references into an immutable tuple `(node.right, node.left)`), then binds them to the left-hand attributes atomically.

### 2. Preorder vs Postorder Inversion Equivalence:
* **Top-Down Preorder Invariant:** Swap `curr.left` and `curr.right` *on entry*, then recursively invert the new subtrees:
  $$\text{swap}(curr) \quad \longrightarrow \quad \text{invert}(curr.left) \quad \longrightarrow \quad \text{invert}(curr.right)$$
* **Bottom-Up Postorder Invariant:** Invert subtrees *first*, then swap their resulting references on exit:
  $$\text{invert}(curr.left) \quad \longrightarrow \quad \text{invert}(curr.right) \quad \longrightarrow \quad \text{swap}(curr)$$
Both paradigms produce identical mirror trees with $\mathcal{O}(N)$ time and $\mathcal{O}(H)$ stack space!

### 3. The Inorder Inversion Anti-Pattern Trap:
Attempting to invert using **Inorder** ($Left \to Swap \to Right$) fails:
* You invert the left subtree.
* You swap left and right pointers (so the inverted left subtree is now on the right!).
* You descend into the new right child... which was the left child you just inverted!
* Result: The original right subtree is never inverted, and the left subtree is inverted twice!

---

## 👁️ 3. Visual Execution Models & State Transition Table

### Tree Topology for Trace:
```text
       ORIGINAL TREE                             INVERTED TREE (MIRROR)
           [ 4 ]                                         [ 4 ]
          /     \                                       /     \
       [ 2 ]   [ 7 ]           ========►             [ 7 ]   [ 2 ]
       /   \   /   \                                 /   \   /   \
     [1]  [3] [6]  [9]                             [9]  [6] [3]  [1]
```

### Complete Postorder Inversion State Transition Table (Learner's Solution):
| Step | Node Evaluated | Subtree Inversion Calls | Pointers Swapped | Resulting Subtree at Node |
| :---: | :---: | :---: | :---: | :---: |
| **0** | `Node(1)` | Left `None`, Right `None` | `1.left, 1.right = None, None` | `[1]` (Leaf unchanged) |
| **1** | `Node(3)` | Left `None`, Right `None` | `3.left, 3.right = None, None` | `[3]` (Leaf unchanged) |
| **2** | `Node(2)` | Returned `[1]` and `[3]` | `2.left = [3], 2.right = [1]` | `[2]` with Left=[3], Right=[1] |
| **3** | `Node(6)` | Left `None`, Right `None` | `6.left, 6.right = None, None` | `[6]` (Leaf unchanged) |
| **4** | `Node(9)` | Left `None`, Right `None` | `9.left, 9.right = None, None` | `[9]` (Leaf unchanged) |
| **5** | `Node(7)` | Returned `[6]` and `[9]` | `7.left = [9], 7.right = [6]` | `[7]` with Left=[9], Right=[6] |
| **6** | `Node(4)` (Root) | Returned `[2]` and `[7]` | `4.left = [7], 4.right = [2]` | **Root [4] completely inverted!** |

---

## 🐍 4. Code Implementation (The 4 Execution Paradigms)

### Paradigm 1: Bottom-Up Postorder (Learner's Accepted Solution)
```python
class SolutionPostorder:
    def _swap_childs(self, parent: TreeNode | None) -> TreeNode | None:
        if not parent:
            return None

        # Postorder: invert children completely first
        left = self._swap_childs(parent.left)
        right = self._swap_childs(parent.right)

        # Wire inverted subtrees to opposite sides
        parent.left = right
        parent.right = left

        return parent

    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        return self._swap_childs(root)
```

### Paradigm 2: Top-Down Preorder with Atomic Tuple Swap
```python
class SolutionPreorder:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        # Preorder: swap current node pointers immediately on entry
        root.left, root.right = root.right, root.left

        # Recursively invert the new left and right subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
```

### Paradigm 3: Iterative BFS Level-Order Queue (Horizontal Wavefront)
```python
from collections import deque

class SolutionBFS:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        queue = deque([root])

        while queue:
            curr = queue.popleft()

            # Swap children at current horizontal node
            curr.left, curr.right = curr.right, curr.left

            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)

        return root
```

### Paradigm 4: Manual Explicit LIFO Stack (Heap Stack)
```python
class SolutionManualStack:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        stack = [root]

        while stack:
            curr = stack.pop()
            curr.left, curr.right = curr.right, curr.left

            if curr.left:
                stack.append(curr.left)
            if curr.right:
                stack.append(curr.right)

        return root
```

---

## 🔬 5. Hardware Reality & Memory Layout

```text
Title: In-Place Pointer Rewiring in Process Heap Memory
========================================================================================
1. Memory In-Place Mutation:
   - Node objects are NEVER reallocated or destroyed.
   - Only the 8-byte pointer addresses stored in `node.left` and `node.right` are overwritten.
   - Space complexity is strictly O(H) for execution frames (where H is tree height).
   - Zero auxiliary heap churn.

2. Recursion Frame Comparison:
   - Preorder vs Postorder: Both consume O(H) stack frames (~128 bytes each).
   - Iterative BFS: Queue stores O(W) node pointers where W is maximum tree width.
   - For a full binary tree with N = 1,000,000 nodes:
     * DFS Stack Depth: ~20 frames (~2.5 KB).
     * BFS Queue Width: ~500,000 node pointers (~4 MB).
     * DFS is significantly more memory-efficient on balanced trees!
========================================================================================
```

---

## ⚠️ 6. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Tree Inversion Practice
========================================================================================
1. The Overwrite Blindness Trap (Sequential Assignment Bug):
   - Mistake: Writing:
       curr.left = curr.right
       curr.right = curr.left
   - Why it fails: The first assignment overwrites `curr.left` with `curr.right`.
     The second line then assigns the newly overwritten `curr.left` (which is already `curr.right`)
     back to `curr.right`! The original left child reference is lost forever.
   - Correct: Use Python's atomic tuple swap `curr.left, curr.right = curr.right, curr.left`
     or assign through a temporary variable.

2. The Inorder Inversion Double-Flip Bug:
   - Mistake: Writing:
       self.invertTree(root.left)
       root.left, root.right = root.right, root.left
       self.invertTree(root.right)
   - Why it fails: Because `root.left` was swapped to `root.right`, the second recursive call
     re-inverts the same subtree that was already inverted!
   - Correct: Stick strictly to Preorder (swap before descent) or Postorder (swap after descent).

3. Returning None Instead of Root:
   - Mistake: Forgetting to return `root` at the end of `invertTree`.
   - Why it fails: LeetCode test harnesses expect the reference to the inverted tree's root.
     Returning None causes tests to report an empty tree.
========================================================================================
```
