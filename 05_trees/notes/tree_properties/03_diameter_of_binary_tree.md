# 🌉 Variation 3: Diameter of Binary Tree (The Dual Responsibility Pattern)

> **Core Identity:** Calculating the longest path between any two nodes in a binary tree (measured in number of edges). Solved via bottom-up postorder traversal where each node executes two concurrent contracts: returning its own scalar branch height to its parent while evaluating the bridge span across its children against a global maximum tracker.  
> **Master Anchor Problem:** [LeetCode #543 (Diameter of Binary Tree)](../../code/tree_properties/06_lc543_diameter_of_binary_tree.py) 🟢 Accepted.  
> **Related Variations:** [Variation 01: Maximum Depth](01_max_depth.md), [Variation 04: Balanced Binary Tree](04_balanced_binary_tree.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Diameter of Binary Tree (LeetCode 543)](https://youtu.be/bkxqA8Rfv04)** — Clear visual breakdown of why the diameter does not necessarily pass through the root and how height bubbles upward.
- 🎥 **[Striver — Diameter of a Binary Tree (Optimal Solution)](https://youtu.be/Rezetez59Nk)** — Detailed call stack trace demonstrating the $\mathcal{O}(N)$ postorder transition versus naive $\mathcal{O}(N^2)$ height-calling.
- 🎥 **[Abdul Bari — Tree Traversals & Properties](https://youtu.be/4_UFgu8q9jM)** — Foundational theory of node heights, edges vs nodes, and subtree decomposition.

---

## 🌍 1. Physical Metaphor: The Wishbone & Mountain Ridge Peak

### A. The Wishbone / Coat Hanger
Imagine every node in a tree is holding a **wishbone** with a center joint, a left prong, and a right prong:
* **The Bridge Across:** If you pull a ribbon from the bottom tip of the left prong, up through the center joint, and down to the bottom tip of the right prong, the total length is:
  $$\text{Bridge Span} = \text{Length of Left Prong} + \text{Length of Right Prong}$$
* **The Single Hook to Parent:** The parent node above can only hang onto this wishbone from above. A single straight ribbon descending from the parent can only travel down **one** of the two prongs (whichever is deeper). It cannot split into both!
* Therefore, a node reports $\mathbf{1 + \max(\text{left}, \text{right})}$ to its parent, but tests $\mathbf{\text{left} + \text{right}}$ against the record book.

### B. The Mountain Ridge Trail (The Off-Root Peak)
Two hikers start in separate deep valleys and hike toward each other. The longest path must pass over a single highest mountain summit (the **apex turning point**).
* If the highest peak in the whole mountain range has a huge drop on both sides, the longest trail passes over that summit.
* Crucially, the apex summit **does not need to be the root of the tree**. A deep left subtree can contain two massive mountain branches that form a wider span than any trail passing through the global root!

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. Definition of Diameter in Edges:
$$\text{Number of Edges} = (\text{Number of Nodes on Path}) - 1$$
* An empty tree (`None`) has height $0$ and diameter $0$.
* A single node (`[42]`) has $1$ node, so its diameter is $1 - 1 = \mathbf{0}$ edges.
* A two-node tree (`[1] -> [2]`) has $2$ nodes, so its diameter is $2 - 1 = \mathbf{1}$ edge.

### 2. The Local Bridge Invariant (Apex Turning Point):
For any node acting as the apex turning point:
$$\text{Local Diameter}(\text{node}) = \text{Height}(\text{node.left}) + \text{Height}(\text{node.right})$$
Notice this is **addition (`+`)**, NOT `max`. You are combining both branches into a single continuous path.

### 3. The Dual Responsibility Principle:
A single recursive function performs two distinct contracts:
* **Contract 1 (Return Value to Parent):** Returns the node's scalar **height**:
  $$\text{Return Value} = 1 + \max(\text{left\_depth}, \text{right\_depth})$$
* **Contract 2 (Side-Effect Mutation to Global Tracker):** Updates the maximum diameter:
  $$\text{running\_max} = \max(\text{running\_max}, \text{left\_depth} + \text{right\_depth})$$

---

## 👁️ 3. Visual Execution Models & State Transition Traces

### A. The Canonical Case vs The Off-Root Case:
```text
Canonical (Passes Through Root)              Off-Root (Bypasses Root Completely)
             [ 1 ] (Apex)                                    [ 1 ]
            /     \                                         /     \
         [ 2 ]   [ 3 ]                                   [ 3 ]    [ 2 ]
        /     \                                         /     \
     [ 4 ]   [ 5 ]                                   [ 4 ]   [ 5 ]
                                                     /           \
  left_h = 2 (path 1->2->4/5)                      [ 6 ]         [ 7 ]
  right_h = 1 (path 1->3)                          /                 \
  Diameter = 2 + 1 = 3 edges                     [ 8 ]               [ 9 ]

                                            At Node [3]:
                                            - left_h = 3 (path 3->4->6->8)
                                            - right_h = 3 (path 3->5->7->9)
                                            - Local Diameter = 3 + 3 = 6 edges!
                                            Path: 8 -> 6 -> 4 -> 3 -> 5 -> 7 -> 9
                                            Root [1] is completely bypassed!
```

### B. State Transition Table for Canonical Tree `[1, 2, 3, 4, 5]`:
| Step | Node Evaluated | `left_depth` | `right_depth` | Local Bridge (`L + R`) | `running_max` Updated | Return to Caller ($1 + \max(L, R)$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | `Node(4)` | $0$ | $0$ | $0 + 0 = 0$ | $\max(0, 0) = \mathbf{0}$ | $1 + \max(0, 0) = \mathbf{1}$ |
| **1** | `Node(5)` | $0$ | $0$ | $0 + 0 = 0$ | $\max(0, 0) = \mathbf{0}$ | $1 + \max(0, 0) = \mathbf{1}$ |
| **2** | `Node(2)` | $1$ (from 4) | $1$ (from 5) | $1 + 1 = 2$ | $\max(0, 2) = \mathbf{2}$ | $1 + \max(1, 1) = \mathbf{2}$ |
| **3** | `Node(3)` | $0$ | $0$ | $0 + 0 = 0$ | $\max(2, 0) = \mathbf{2}$ | $1 + \max(0, 0) = \mathbf{1}$ |
| **4** | `Node(1)` (Root) | $2$ (from 2) | $1$ (from 3) | $2 + 1 = 3$ | $\max(2, 3) = \mathbf{3}$ | $1 + \max(2, 1) = \mathbf{3}$ (ignored!) |
| **Result** | Final Return | — | — | — | **Result: 3** | — |

---

## 🐍 4. Code Implementations

### Paradigm 1: Nested Closure with `nonlocal` (Canonical Optimal SDE Style)
```python
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        running_max = 0

        def diameter_recur(r_node: TreeNode | None) -> int:
            nonlocal running_max
            # Base Case: None has 0 height
            if not r_node:
                return 0

            # Postorder Bottom-Up Descent
            left_depth = diameter_recur(r_node.left)
            right_depth = diameter_recur(r_node.right)

            # Contract 2: Calculate turning bridge across children
            apex_point_total_edges = left_depth + right_depth
            running_max = max(running_max, apex_point_total_edges)

            # Contract 1: Return single deepest branch height to parent
            deepest_branch = max(left_depth, right_depth)
            return 1 + deepest_branch

        # Execute traversal to populate running_max via side-effects
        diameter_recur(root)
        return running_max
```

### Paradigm 2: Pure Functional Tuple Return (No Nonlocal Mutation)
```python
class SolutionPureFunctional:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        """
        Returns (height, max_diameter_in_subtree) at each node,
        completely eliminating mutable state and nonlocal scopes.
        """
        def dfs(node: TreeNode | None) -> tuple[int, int]:
            if not node:
                return (0, 0)  # (height=0, diameter=0)

            left_h, left_d = dfs(node.left)
            right_h, right_d = dfs(node.right)

            # Current node height
            curr_h = 1 + max(left_h, right_h)

            # Best diameter is either through this node OR entirely within a child
            curr_d = max(left_h + right_h, left_d, right_d)

            return (curr_h, curr_d)

        _, best_diameter = dfs(root)
        return best_diameter
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During LC #543 Implementation

1. The Python Integer Immutability Trap in Recursion:
   - Mistake: Passing `max_counter: int` as an argument down the helper:
     `def _merge_heights(node, max_counter): ... max_counter = max(...)`
   - Why it fails: In Python, integers are immutable primitives passed by assignment.
     Rebinding `max_counter` inside a stack frame only creates a local variable for
     that single frame. It NEVER mutates the parent frame, nor does it propagate
     into sibling subtrees (`node.right` still receives the initial 0!).
   - Correct Invariant: Use an outer closure variable with `nonlocal running_max`,
     an instance variable (`self.max_diameter`), or a mutable container (`max_d = [0]`).

2. The Apex Bridge Formula Flaw (Taking max instead of sum):
   - Mistake: Writing `apex_point = max(left_depth, right_depth)`.
   - Why it fails: Taking `max` chooses only ONE branch. A diameter is a continuous
     path that bridges BOTH the left child's deepest leaf AND the right child's deepest leaf.
   - Correct Invariant: Local diameter is ALWAYS the sum: `left_depth + right_depth`.

3. Returning the Helper Function Value Instead of the Accumulator:
   - Mistake: Writing `return diameter_recur(root)`.
   - Why it fails: `diameter_recur` returns `1 + deepest_branch` (the HEIGHT of root).
     For a single node `[42]`, root height is 1, so the function incorrectly returned 1
     instead of 0 edges! Furthermore, if the true diameter was buried inside an off-root
     subtree, returning root's height completely misses the off-root record.
   - Correct Invariant: Call `diameter_recur(root)` to run the walk, then `return running_max`.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(N)$ where $N$ is the number of nodes in the binary tree. Every node is visited exactly once during the postorder traversal.
- **Space Complexity:** $\mathcal{O}(H)$ where $H$ is the height of the tree.
  - In a balanced tree, $H = \mathcal{O}(\log N)$ stack frames.
  - In a degenerate skewed tree, $H = \mathcal{O}(N)$ stack frames.
- **Auxiliary Space:** $\mathcal{O}(1)$ beyond the system call stack frames.
