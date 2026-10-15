# 🪞 Variation 5: Symmetric Tree (The Cross-Branch Mirror Reflection Pattern)

> **Core Identity:** Validating bilateral mirror symmetry of a binary tree across its central vertical axis ($T_1 \cong T_2^{\text{mirror}}$). Solved in optimal $\mathcal{O}(N)$ time and $\mathcal{O}(H)$ space using a dual-node simultaneous traversal comparing outermost branches with outermost branches and innermost branches with innermost branches.  
> **Master Anchor Problem:** [LeetCode #101 (Symmetric Tree)](../../code/tree_properties/08_lc101_symmetric_tree.py) 🟢 Accepted.  
> **Related Variations:** [Variation 02: Invert Binary Tree](02_invert_binary_tree.md), [Variation 04: Balanced Binary Tree](04_balanced_binary_tree.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Symmetric Tree (LeetCode 101)](https://youtu.be/Mao9uzxwvmc)** — The dual-pointer recursive DFS mirror traversal and iterative queue approach.
- 🎥 **[Striver — Check for Symmetrical Binary Tree](https://youtu.be/nKggNAiEpBE)** — Intuitive walk-through explaining why root.left cross-pairs with root.right.
- 🎥 **[Abdul Bari — Binary Tree Operations & Traversals](https://youtu.be/b_N4TXr1630)** — Core tree properties and structural comparison theory.

---

## 🌍 1. Physical Metaphor: The Folding Butterfly Wings

### A. The Paper Butterfly Crease
Imagine drawing a butterfly on a sheet of paper and folding the paper down the central crease:
* The central fold spine represents the vertical axis passing right through the root node `[1]`.
* When folded in half, the **outermost left wing tip** must touch the **outermost right wing tip** ($L.\text{left} \longleftrightarrow R.\text{right}$).
* The **inner left marking** near the crease must touch the **inner right marking** near the crease ($L.\text{right} \longleftrightarrow R.\text{left}$).
* If any wing marking fails to match its counterpart across the fold, bilateral symmetry is broken!

```text
Title: Folding Paper Butterfly Across the Spine

              Left Wing      Spine      Right Wing
              ┌───────┐        │        ┌───────┐
              │ L.left│        │        │R.right│  <-- Outer tips touch
              └───────┘        │        └───────┘
                   │           │            │
              ┌────────┐       │       ┌────────┐
              │ L.right│       │       │ R.left │  <-- Inner markings touch
              └────────┘       │       └────────┘
                               │ (Fold)
```

### B. Production Reality: Bilateral Layout & Chiral Validation
1. **Responsive UI Mirrors:** In bi-directional UI layouts (supporting Left-to-Right and Right-to-Left writing modes like Arabic and Hebrew), layout engines validate that mirrored DOM trees render exact chiral equivalents.
2. **Computational Biology & Chemistry:** Molecular structures and protein folding graphs check for chirality (mirror-image non-superimposability) to verify whether isomers are biologically active.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. Dual-Node Simultaneous Traversal:
A single node pointer cannot determine symmetry because symmetry is not an internal property of one subtree; it is a relational equality between **two distinct counterpart nodes** across the divide.
We must spawn a helper function accepting two pointers: `is_mirror(t1, t2)`.

### 2. The 3-Step Base Case Guard Order:
Before accessing any child pointers or node values, we evaluate three sequential guard conditions:
1. **Both Nodes Empty:** `if not t1 and not t2: return True`  
   *(Matching empty leaves are symmetric).*
2. **Exactly One Node Empty:** `if not t1 or not t2: return False`  
   *(One side has a leaf while the other has a void; structural mismatch).*
3. **Value Mismatch:** `if t1.val != t2.val: return False`  
   *(Values across the fold differ).*

### 3. The Cross-Branch Recursive Handshake:
If both nodes exist and their values are equal, symmetry holds if and only if **both** cross-subtrees are also mirrors:
$$\text{is\_mirror}(t_1, t_2) = (t_1.\text{val} == t_2.\text{val}) \land \text{is\_mirror}(t_1.\text{left}, t_2.\text{right}) \land \text{is\_mirror}(t_1.\text{right}, t_2.\text{left})$$

---

## 👁️ 3. Visual Execution Models & State Transition Traces

### A. Cross-Branch Comparison Mapping:
```text
Title: Binary Tree Mirror Reflection and Cross-Branch Matching

                  [ 1 ]               <-- Central Fold Axis
                 /     \
         t1 ──►[ 2 ]   [ 2 ]◄── t2    <-- Level 1: 2 == 2 (Valid)
              /   \     /   \
           [ 3 ] [ 4 ] [ 4 ] [ 3 ]    <-- Level 2: Cross Pairs
             │     │     │     │
             └─────┼─────┼─────┘      <-- Outers: t1.left (3) == t2.right (3)
                   └─────┘            <-- Inners: t1.right (4) == t2.left (4)
```

### B. Complete Pairwise Execution State Trace for Test 1 `[1, 2, 2, 3, 4, 4, 3]`:
| Step | Node Pair $(t_1, t_2)$ | Condition Evaluated | Outcome | Action Taken |
| :---: | :---: | :---: | :---: | :--- |
| **0** | `(root.left, root.right)` | `Node(2)` vs `Node(2)` | Values match ($2 == 2$) | Spawn outer & inner cross-calls |
| **1** | `(2.left, 2.right)` [Outer] | `Node(3)` vs `Node(3)` | Values match ($3 == 3$) | Spawn cross-calls on 3's children |
| **2** | `(3.left, 3.right)` | `None` vs `None` | Both empty | Returns `True` |
| **3** | `(3.right, 3.left)` | `None` vs `None` | Both empty | Returns `True` (Outer branch valid) |
| **4** | `(2.right, 2.left)` [Inner] | `Node(4)` vs `Node(4)` | Values match ($4 == 4$) | Spawn cross-calls on 4's children |
| **5** | `(4.left, 4.right)` | `None` vs `None` | Both empty | Returns `True` |
| **6** | `(4.right, 4.left)` | `None` vs `None` | Both empty | Returns `True` (Inner branch valid) |
| **Final** | `isSymmetric` | Conjunction of all pairs | `True and True` | **Result: True** |

---

## 🐍 4. Code Implementations

### Paradigm 1: Recursive DFS Dual-Pointer (The Accepted Learner Solution)
```python
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def is_mirror(left_b1: TreeNode | None, right_b2: TreeNode | None) -> bool:
            # 1. Both are empty leaves -> perfectly mirrored!
            if not left_b1 and not right_b2:
                return True

            # 2. Exactly one is empty -> structural asymmetry!
            if not left_b1 or not right_b2:
                return False

            # 3. Values don't match across the fold -> asymmetry!
            if left_b1.val != right_b2.val:
                return False

            # 4. Recursive cross-handshake: Outers AND Inners
            return is_mirror(left_b1.left, right_b2.right) and is_mirror(
                left_b1.right, right_b2.left
            )

        return is_mirror(root.left, root.right)
```

### Paradigm 2: Iterative BFS Queue (Level-by-Level Pair Batching)
```python
from collections import deque

class SolutionIterative:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        # Queue stores pairs of nodes that must mirror each other
        queue = deque([(root.left, root.right)])

        while queue:
            t1, t2 = queue.popleft()

            if not t1 and not t2:
                continue
            if not t1 or not t2:
                return False
            if t1.val != t2.val:
                return False

            # Push cross-pairs: Outer pair, then Inner pair
            queue.append((t1.left, t2.right))
            queue.append((t1.right, t2.left))

        return True
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During LC #101 Implementation

1. The Intra-Node Sibling Comparison Trap:
   - Mistake: Defining `_sem_watch(p_node)` and checking `p_node.left.val == p_node.right.val`.
   - Why it fails: Sibling children under the same parent do NOT need to match! In Test 1,
     left node [2] has children [3] and [4]. Checking 3 == 4 evaluates to False, erroneously
     failing a perfectly symmetric tree.
   - Correct Invariant: A node's left child mirrors the OTHER counterpart's right child
     across the fold (t1.left == t2.right), NOT its own sibling.

2. The `not all()` Truthiness Inversion Trap:
   - Mistake: Writing `if not all((t1, t2)): return True`.
   - Why it fails: If t1 is None and t2 is TreeNode(3), `all((None, 3))` is False! Negating
     it (`not False`) produces True! This caused missing children to be treated as valid
     mirror matches, letting asymmetric trees pass as True.
   - Correct Invariant: Use explicit boolean checks:
     `if not t1 and not t2: return True` (both empty)
     `if not t1 or not t2: return False` (exactly one empty).

3. The Independent Subtree Self-Symmetry Fallacy:
   - Mistake: Calling `self.isSymmetric(root.left)` and `self.isSymmetric(root.right)` separately.
   - Why it fails: `isSymmetric` takes only one node. Calling it on `root.left` asks whether
     the left wing mirrors ITSELF. It discards `root.right` from scope, making cross-tree
     comparisons mathematically impossible.
   - Correct Invariant: All recursion must happen INSIDE `is_mirror(t1, t2)` passing
     cross-paired tuples: `(t1.left, t2.right)` and `(t1.right, t2.left)`.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(N)$ where $N$ is the number of nodes in the binary tree. We visit each node at most once during pairwise comparison.
- **Space Complexity:** $\mathcal{O}(H)$ where $H$ is the height of the tree for recursion stack frames.
  - In a balanced tree, $H = \mathcal{O}(\log N)$.
  - In a degenerate skewed tree, $H = \mathcal{O}(N)$.
- **Auxiliary Space:** $\mathcal{O}(1)$ auxiliary memory beyond the call stack frames.
