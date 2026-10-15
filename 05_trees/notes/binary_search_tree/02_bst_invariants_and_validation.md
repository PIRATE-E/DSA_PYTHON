# 🌲 Variation 2: BST Invariants, Range Bounding & Validation

> **Core Identity:** Enforcing the global sorted invariant $L < \text{Root} < R$ across all ancestral levels. Validated via **Preorder Top-Down Range Propagation** ($\text{lower} < \text{curr.val} < \text{upper}$) or **Inorder Monotonicity Verification** ($\text{prev.val} < \text{curr.val}$). Solved in optimal $\mathcal{O}(N)$ time and $\mathcal{O}(H)$ auxiliary space.  
> **Master Anchor Problems:** [LeetCode #98 (Validate Binary Search Tree)](../../code/binary_search_tree/10_lc98_validate_binary_search_tree.py) 🟢 Accepted, [LeetCode #230 (Kth Smallest Element in a BST)](../../code/binary_search_tree/13_lc230_kth_smallest_in_bst.py) 🟢 Accepted.  
> **Related Variations:** [Variation 01: Search in a BST](01_search_in_bst.md), [Variation 03: Lowest Common Ancestor](03_lowest_common_ancestor_lca.md), [Variation 04: Kth Smallest Element](04_kth_smallest_in_bst.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Validate Binary Search Tree (LeetCode 98)](https://youtu.be/s6ATEkipzow)** — Clear visual explanation of why local checks fail and how global interval bounds solve it.
- 🎥 **[Abdul Bari — Binary Search Tree Operations](https://youtu.be/cySVml6e_Fc)** — Insertion, deletion, search, and mathematical proof of the inorder sorted property.
- 🎥 **[Striver — Check if a Tree is a BST or BT](https://youtu.be/f-sj7I5oXEI)** — Step-by-step breakdown of range propagation bounds.

---

## 🌍 1. Physical Metaphor: The Airport Security Conveyor Diverter

Imagine an automated luggage-routing hub at an international airport:
* Bags are weighed in kilograms as they travel down conveyor belts.
* At the main security diverter (**Root = 50kg**):
  * Any bag $< 50\text{kg}$ is diverted to the **Left Belt**.
  * Any bag $> 50\text{kg}$ is diverted to the **Right Belt**.
* At the next diverter on the Right Belt (**Node = 75kg**):
  * Even if a bag goes left from $75\text{kg}$, it is still on the Right Belt of the $50\text{kg}$ diverter!
  * Therefore, that bag **must be greater than $50\text{kg}$ AND less than $75\text{kg}$** ($50 < \text{bag} < 75$).
* A single bag violating any ancestral limit jams the sorting facility.

```text
Title: Ancestral Conveyor Limits vs Local Diverter Trap

                       [ 50kg ]  Allowed Corridor: (-∞, +∞)
                      /        \
   Corridor: (-∞, 50)[ ... ]   [ 75kg ]  Corridor: (50, +∞)
                               /      \
            Corridor: (50, 75)[ 40kg ] [ ... ]
                                ▲
                                └─ JAMMED! 40kg < 75kg (locally valid),
                                   BUT 40kg <= 50kg (violates Root 50kg limit)!
```

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. Global Ancestral Range Propagation (Preorder NLR):
For every node `curr` in the tree, its value must reside strictly within an ancestral interval:
$$\text{lower} < \text{curr.val} < \text{upper}$$
* **Node (N):** Validate `curr` against `(lower, upper)` first. If out of bounds $\implies$ return `False` immediately.
* **Left Subtree (L):** When branching left, `curr.val` becomes the ceiling: interval clips to `(lower, curr.val)`.
* **Right Subtree (R):** When branching right, `curr.val` becomes the floor: interval clips to `(curr.val, upper)`.
* Because the current node is evaluated **before** its children, this is fundamentally a **Preorder Traversal (NLR)**.

### 2. Inorder Monotonicity Theorem (Inorder LNR):
An Inorder Traversal (`Left ──► Node ──► Right`) of ANY valid BST visits nodes in **strictly monotonically increasing order**:
$$\text{Inorder}(T) = [v_1, v_2, v_3, \dots, v_n] \quad \text{where} \quad v_1 < v_2 < v_3 < \dots < v_n$$
* Tracking `prev_val` during an inorder traversal: every node must satisfy $\text{curr.val} > \text{prev\_val}$.

### 3. Strict Inequality Rule:
Standard BSTs on LeetCode require **strict inequalities** ($<$ and $>$). Duplicate keys are strictly invalid.

---

## 👁️ 3. Visual Execution Models

### A. Preorder Range Propagation State Trace

```text
Title: Step-by-Step Range Clipping on Tree [5, 4, 6, None, None, 3, 7]

Step 1: Root [5] receives (-∞, +∞).
        Check: -∞ < 5 < +∞ ──► VALID!
        Spawn Left:  recurs(4, -∞, 5)
        Spawn Right: recurs(6, 5, +∞)

Step 2: Node [4] receives (-∞, 5).
        Check: -∞ < 4 < 5 ──► VALID!
        Children are None ──► Left branch valid.

Step 3: Node [6] receives (5, +∞).
        Check: 5 < 6 < +∞ ──► VALID!
        Spawn Left:  recurs(3, 5, 6)
        Spawn Right: recurs(7, 6, +∞)

Step 4: Node [3] receives (5, 6).
        Check: 5 < 3 < 6 ──► 3 is NOT > 5!
        VIOLATION DETECTED! ──► Returns False immediately!
```

### B. State Transition Benchmark Matrix

| Node Evaluated | Inherited Bounds `(lower, upper)` | Validity Equation | Evaluation Verdict |
| :--- | :---: | :--- | :--- |
| **Root `[5]`** | `(-inf, +inf)` | $- \infty < 5 < +\infty$ | 🟢 Valid |
| **Left Child `[4]`** | `(-inf, 5)` | $- \infty < 4 < 5$ | 🟢 Valid |
| **Right Child `[6]`** | `(5, +inf)` | $5 < 6 < +\infty$ | 🟢 Valid |
| **Node `[3]` (under 6)** | `(5, 6)` | $5 < 3 < 6$ ($3 \le 5$) | 🔴 **INVALID (Fails)** |
| **Node `[7]` (under 6)** | `(6, +inf)` | $6 < 7 < +\infty$ | 🟢 Valid |

---

## 🐍 4. Code Implementations

### Paradigm 1: Preorder Top-Down Range Bounding (The Accepted Learner Solution — Optimal)
```python
from typing import Optional

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid_relation(ls: float, curr: Optional[TreeNode], gr: float) -> bool:
            # Base Case: Empty spot is trivially valid
            if not curr:
                return True

            # Node (N): Short-circuit on failure
            if not (ls < curr.val < gr):
                return False

            # Left (L) & Right (R): Delegate with shrunk ancestral corridors
            return valid_relation(ls, curr.left, curr.val) and valid_relation(
                curr.val, curr.right, gr
            )

        return valid_relation(float("-inf"), root, float("inf"))
```

### Paradigm 2: Iterative Inorder Monotonicity Stack Walk
```python
from typing import Optional

class SolutionInorder:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = []
        curr = root
        prev_val = float("-inf")

        while stack or curr:
            # Walk down to the leftmost spine node
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()

            # Monotonicity check: Every node must be strictly greater than previous
            if curr.val <= prev_val:
                return False
            prev_val = curr.val

            curr = curr.right

        return True
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During BST Validation Practice

1. The Inverted Guard Trap (Short-Circuiting on Success):
   - Mistake: Writing `if ls < curr.val < gr: return True`.
   - Why it fails: At the root, -∞ < root.val < +∞ is ALWAYS True. The function returned True
     on line 1 of execution, declaring the whole tree valid without ever checking any child!
   - Correct Invariant: In validation, short-circuit on FAILURE (`if not (...): return False`).
     Never declare a tree valid until all descendants have been inspected.

2. The Self-Comparison Flaw ($X < X$ is Always False):
   - Mistake: Setting `gr = curr.right.val` (e.g. 3) and then checking `curr.right.val < gr` (3 < 3).
   - Why it fails: No number is strictly less than itself. This caused every valid BST with a
     right child to evaluate to False!
   - Correct Invariant: Never compare a node to itself. Pass ancestral bounds down as arguments.

3. The Short-Circuiting of Incomplete Nodes:
   - Mistake: Writing `if not curr.left: return True` to avoid AttributeError.
   - Why it fails: In a binary tree, nodes can have only one child. If left child is None,
     returning True immediately skips the right child entirely, ignoring invalid right nodes!
   - Correct Invariant: Base case checks only the node itself: `if not curr: return True`.

4. State Pollution via `nonlocal` in Recursive Trees:
   - Mistake: Using `nonlocal ls, gr` to mutate shared variables across recursion frames.
   - Why it fails: Left and right branches are independent parallel paths. Mutating a shared
     variable in the left branch permanently corrupts the corridor for the right branch.
   - Correct Invariant: Pass immutable arguments `(lower, upper)` through stack frames.

5. The Local Child Comparison Trap:
   - Mistake: Only checking `curr.left.val < curr.val < curr.right.val`.
   - Why it fails: Validating only immediate children misses deep ancestors. A right child's
     left grandchild could be smaller than the root.
   - Correct Invariant: Enforce global ancestral intervals: `lower < curr.val < upper`.

6. 32-Bit Integer Boundary Limits:
   - Mistake: Initializing bounds to `-2^31` and `2^31 - 1`.
   - Why it fails: If tree contains valid nodes with INT_MIN or INT_MAX values, strict
     comparison incorrectly rejects them.
   - Correct Invariant: Always initialize bounds with `float("-inf")` and `float("inf")`.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(N)$ where $N$ is the number of nodes in the binary tree.
  - In the worst case (valid BST), every single node is visited exactly once.
  - In the best/average case (invalid BST), short-circuits in $\mathcal{O}(1)$ or $\mathcal{O}(H)$ upon the first violation.
- **Space Complexity:** $\mathcal{O}(H)$ auxiliary space on the recursion call stack, where $H$ is the height of the tree.
  - Balanced Tree: $H = \mathcal{O}(\log N)$ call stack frames.
  - Skewed Tree: $H = \mathcal{O}(N)$ call stack frames in worst-case degenerate trees.
