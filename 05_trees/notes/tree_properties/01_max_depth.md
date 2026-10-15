# 📏 Variation 1: Tree Height & Maximum Depth

> **Core Identity:** Calculating bottom-up scalar height where parents combine child dimensions: Height is the longest branch from a node down to a leaf.  
> **Master Anchor Problem:** [LeetCode #104 (Maximum Depth of Binary Tree)](../../code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py) 🟢 Accepted.  
> **Related Variations:** [Variation 03: Diameter of Binary Tree (LeetCode #543)](03_diameter_of_binary_tree.md) 🟢 Accepted.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Maximum Depth of Binary Tree (LeetCode 104)](https://youtu.be/hTM3phJS6GE)** — Visual walk-through of recursive DFS vs iterative BFS depth tracking.
- 🎥 **[NeetCode — Diameter of Binary Tree (LeetCode 543)](https://youtu.be/bkxqA8Rfv04)** — Explaining why the longest path does not necessarily pass through the root.
- 🎥 **[Striver — Maximum Depth / Height of Binary Tree](https://youtu.be/eD3tm276goI)** — Postorder call stack tracing and height derivation.

---

## 🌍 1. Physical Metaphor: Corporate Reporting Hierarchy & Suspension Cables

### A. The Corporate Reporting Ladder (Maximum Depth)
Imagine a CEO who wants to calculate the maximum management depth of their company:
* The CEO does not personally count every employee across the company.
* Instead, the CEO asks their VP of Engineering and VP of Sales: *"What is the deepest reporting chain in your division?"*
* The VPs delegate the exact same question to their Directors, who ask their Engineering Managers.
* When a team lead asks an individual contributor with zero direct reports (**None child**), the base case responds with **depth 0**.
* Each manager takes the maximum depth reported by their teams and adds **1** for themselves!
* This is **Postorder Traversal ($Left \to Right \to Node$)**: a parent cannot calculate its own depth until both subtrees have completely reported back.

### B. Suspension Bridge Cables (Diameter)
Think of a suspension bridge supported by towers:
* **Height:** The length of the longest suspension cable hanging from a given tower down to the road bed.
* **Diameter:** The longest contiguous cable path you can walk between any two endpoints across the entire bridge.
* Even if the center tower is tall, two mountain peaks on the side might support an even wider span between them (**Diameter without Root**).

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. Height / Depth Recurrence Invariant:
$$\text{Depth}(\text{node}) = 1 + \max(\text{Depth}(\text{node.left}), \text{Depth}(\text{node.right}))$$
* **Base Case:** An empty subtree (`None`) has a depth/height of $0$.
* **Leaf Node:** $\text{Depth} = 1 + \max(0, 0) = 1$.

### 2. Diameter Invariant:
The diameter passing through any given `node` as its highest turning point is:
$$\text{Diameter}(\text{node}) = \text{Height}(\text{node.left}) + \text{Height}(\text{node.right})$$

### 3. The Dual Responsibility Principle:
For Diameter problems, a recursive helper function computes and returns **Height** to its parent caller, while simultaneously updating a global tracker for **Diameter** (`max_diameter = max(max_diameter, left_h + right_h)`).

---

## 👁️ 3. Visual Execution Models & State Transition Table

### Tree Topology for Trace:
```text
          [ 3 ]
         /     \
      [ 9 ]   [ 20 ]
              /    \
            [15]   [ 7 ]
```

### Complete Bottom-Up State Transition Table for LC #104:
| Step | Node Evaluated | Left Child Return | Right Child Return | Computed Return Value ($1 + \max(L, R)$) | Returned To |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | `Node(9).left` | `None` $\to 0$ | — | $0$ | `Node(9)` |
| **1** | `Node(9).right`| — | `None` $\to 0$ | $0$ | `Node(9)` |
| **2** | `Node(9)` | $0$ | $0$ | $1 + \max(0, 0) = \mathbf{1}$ | `Node(3)` |
| **3** | `Node(15)` | $0$ | $0$ | $1 + \max(0, 0) = \mathbf{1}$ | `Node(20)` |
| **4** | `Node(7)` | $0$ | $0$ | $1 + \max(0, 0) = \mathbf{1}$ | `Node(20)` |
| **5** | `Node(20)` | $1$ (from 15) | $1$ (from 7) | $1 + \max(1, 1) = \mathbf{2}$ | `Node(3)` |
| **6** | `Node(3)` (Root) | $1$ (from 9) | $2$ (from 20) | $1 + \max(1, 2) = \mathbf{3}$ | **Caller (Result: 3)** |

---

## 🐍 4. Code Implementation (The 4 Execution Paradigms)

### Paradigm 1: Self-Recursive Bottom-Up Postorder (Optimal DFS)
```python
class SolutionDFS:
    def maxDepth(self, root: TreeNode | None) -> int:
        # Base Case: Empty subtree contributes 0 depth
        if not root:
            return 0

        # Postorder Divide & Conquer: recurse left and right
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Bubble up: 1 (current node) + longest child branch
        return 1 + max(left_depth, right_depth)
```

### Paradigm 2: Manual Explicit LIFO Stack (Heap Stack)
```python
class SolutionManualStack:
    def maxDepth(self, root: TreeNode | None) -> int:
        """
        Eliminates C call-stack frame exhaustion by maintaining an explicit
        heap-allocated Python list stack storing (node, current_depth) tuples.
        """
        if not root:
            return 0

        stack: list[tuple[TreeNode, int]] = [(root, 1)]
        max_depth = 0

        while stack:
            curr, depth = stack.pop()
            max_depth = max(max_depth, depth)

            # LIFO: Push right first so left is popped and evaluated first
            if curr.right:
                stack.append((curr.right, depth + 1))
            if curr.left:
                stack.append((curr.left, depth + 1))

        return max_depth
```

### Paradigm 3: Advanced Python Generator Coroutine (`yield from` & PEP 380)
```python
class SolutionGenerator:
    def _max_depth_gen(self, node: TreeNode | None):
        """
        Generator coroutine for maximum depth using Python's `yield from` delegation.
        Suspends the active generator frame on the heap while child subgenerators run.
        The child return value is unpacked from StopIteration.value into local variables.
        """
        if node is None:
            return 0

        left_depth = yield from self._max_depth_gen(node.left)
        right_depth = yield from self._max_depth_gen(node.right)

        return 1 + max(left_depth, right_depth)

    def maxDepth(self, root: TreeNode | None) -> int:
        """Driver loop: executes the generator coroutine to completion."""
        gen = self._max_depth_gen(root)
        try:
            next(gen)
            return 0
        except StopIteration as e:
            return e.value
```

#### 🧠 Deep Dive: How Python Generators Model LIFO / DFS
```text
Title: Python Generator Delegation & Suspension Lifecycle (PEP 380)
========================================================================================
1. Heap Frame Suspension:
   Unlike standard C call-stack frames that must unwind in rigid physical stack order,
   a Python generator object (`PyGenObject`) stores its execution state (`PyFrameObject`)
   directly on the process heap. It can pause at any instruction and resume later.

2. Delegation Pipe (`yield from`):
   When `left_depth = yield from self._max_depth_gen(node.left)` executes:
   - The parent generator pauses its own execution frame.
   - It establishes a direct bidirectional channel to the newly created child generator.
   - Execution control transfers to the child (diving down the LEFT branch first -> DFS!).

3. Return Value Transmission via `StopIteration`:
   - When a generator executes `return value`, Python raises `StopIteration(value)`.
   - PEP 380 automatically intercepts this `StopIteration` inside the caller frame,
     extracts `e.value`, and assigns it to `left_depth` without crashing!
   - The parent then unpauses and proceeds to `right_depth = yield from ...`.
========================================================================================
```

### Paradigm 4: Iterative BFS Level-Order Queue (Alternative Wavefront)
```python
from collections import deque

class SolutionBFS:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        queue = deque([root])
        depth = 0

        # Each iteration of the outer loop processes exactly ONE horizontal level
        while queue:
            level_size = len(queue)
            for _ in range(level_size):
                curr = queue.popleft()
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            depth += 1

        return depth
```

---

## 🔬 5. Hardware Reality: Call Stack Cost & Complexity

```text
Title: Memory Footprint of Maximum Depth Algorithms
========================================================================================
1. Recursive DFS:
   - Time Complexity:  O(N) — Every node is visited exactly once.
   - Space Complexity: O(H) — Call stack depth equals the height of the tree.
     * Balanced Tree:  H = log2(N)  -> For N = 1,000,000, H ~ 20 stack frames (negligible).
     * Skewed Tree:    H = N        -> For N = 10,000, hits sys.getrecursionlimit()!

2. Iterative BFS:
   - Time Complexity:  O(N) — Every node enqueued and dequeued once.
   - Space Complexity: O(W) — Queue holds the maximum width (leaves at the base).
     * Full Binary Tree: Max width W = N / 2 nodes stored in queue heap memory.
========================================================================================
```

---

## ⚠️ 6. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Depth & Tree Property Practice
========================================================================================
1. Redundant Wrapper Function Trap:
   - Mistake: Writing an extra helper `_depth(node)` when `maxDepth(root)` already has the
     exact required signature `(TreeNode | None) -> int` and requires no extra accumulator.
   - Fix: Call `self.maxDepth(root.left)` directly to write concise, idiomatically clean code.

2. Global Mutable State Pollution:
   - Mistake: Using a class-level variable `self.max_depth` and updating it top-down
     in an accumulator fashion without resetting between multiple test runs.
   - Fix: Use pure functional bottom-up return values `1 + max(L, R)`. It is stateless,
     thread-safe, and deterministic.

3. Nodes vs Edges Confusion in Diameter:
   - Mistake: Returning `left_h + right_h + 1` for diameter.
   - Why it fails: Diameter on LeetCode represents the number of EDGES along the path,
     not nodes.
   - Correct: `diameter = left_h + right_h`. (Number of edges = number of nodes - 1).

4. Assuming Longest Path Always Passes Through Root:
   - Mistake: Computing `maxDepth(root.left) + maxDepth(root.right)` only at the root for diameter.
   - Why it fails: A lopsided deep branch on the left may contain a diameter greater than
     any path passing through the global root!
   - Correct: Evaluate `left_h + right_h` at EVERY node during bottom-up traversal.
========================================================================================
```
