# 🌳 Tree Patterns Master Guide — The SDE Interview Taxonomy & Umbrella Architecture

> **Primary Objective:** Master non-linear hierarchical data structures from absolute zero to SDE interview readiness. Within 30 seconds of reading any tree problem, classify it into its core domain, determine traversal direction (Top-Down vs Bottom-Up, DFS vs BFS), and define the recursive invariant.

---

## 🧠 U1: Core Philosophy & Mental Models

In linear data structures (Arrays, Linked Lists, Stacks), every element has exactly **one predecessor and one successor**. In **Trees**, data branches hierarchically: every node has **one parent but multiple children**.

### 1. The Physical Metaphor: The Corporate Organization Chart
Imagine an enterprise company hierarchy:
* **The CEO (Root):** The single top-level node with no supervisor (`parent is None`).
* **The Managers (Internal Nodes):** Nodes that report to an executive above them and supervise junior employees below them (`left` and `right` child pointers).
* **The Individual Contributors (Leaves):** Nodes at the very bottom with no subordinates (`left is None and right is None`).
* **The Reporting Chain (Path):** A direct sequence of managerial delegation from the CEO down to an individual contributor.

### 2. The Nature of Tree Recursion: Subproblem Self-Similarity
A tree is not just a single data structure; **it is a root node connected to smaller, independent trees (subtrees)**:
$$\text{Tree}(T) = \text{Root} + \text{Tree}(T_{\text{left}}) + \text{Tree}(T_{\text{right}})$$
Because every subtree is identical in structure to the entire tree, **almost every tree problem is solved using recursion** (letting the system call stack solve the subtrees).

---

## 🗺️ U2: Grand Strategy Taxonomy (The 4 Domains)

```text
Title: Topic 5 (Trees) 4-Domain Architectural Taxonomy
========================================================================================
                                     [TOPIC 5: TREES]
                                             │
      ┌──────────────────┬───────────────────┴──────────────────┬──────────────────┐
      ▼                  ▼                                      ▼                  ▼
[DOMAIN 1:           [DOMAIN 2:                             [DOMAIN 3:         [DOMAIN 4:
 TRAVERSALS]          STRUCTURAL PROPERTIES]                 BST MECHANICS]     CONSTRUCTION & I/O]
      │                  │                                      │                  │
 ├── Preorder (NLR)  ├── Maximum Depth / Height             ├── BST Search     ├── Preorder + Inorder
 ├── Inorder (LNR)   ├── Diameter (Max Path Between Leaves) ├── BST Validation ├── Postorder + Inorder
 ├── Postorder (LRN) ├── Balanced Binary Tree Invariant     ├── BST Insert/Del ├── Tree Serialization
 └── Level-Order BFS └── Subtree Inversion & Symmetry       └── LCA (BST/BT)   └── Codec Deserialization
========================================================================================
```

---

## 🧭 U3: The Master 30-Second SDE Decision Tree

```text
Title: Tree Problem SDE 30-Second Classification Decision Tree
====================================================================================================
Do you need to process the tree level-by-level, find the shortest path, or group nodes by horizontal depth?
 ├── YES ──► Use BREADTH-FIRST SEARCH (BFS) with a FIFO Queue (`collections.deque`)
 │           Record `level_size = len(queue)` at the start of each layer.
 │           (Examples: Level Order Traversal LC #102, Zigzag Level Order LC #103)
 │
 └── NO  ──► Use DEPTH-FIRST SEARCH (DFS) / RECURSION
             │
             ├── Is the tree a BINARY SEARCH TREE (BST) with key ordering (L < Root < R)?
             │    ├── YES ──► Leverage BST Sorting Invariant:
             │    │           - Target < curr.val ──► search Left subtree only!
             │    │           - Target > curr.val ──► search Right subtree only!
             │    │           - Inorder traversal yields strictly SORTED array.
             │    │           (Examples: Validate BST LC #98, LCA in BST LC #235)
             │    │
             │    └── NO  ──► General Binary Tree: What direction does information flow?
             │                 │
             │                 ├── BOTTOM-UP (Postorder / Divide & Conquer):
             │                 │   Parent node requires answers calculated by both children before
             │                 │   calculating its own answer.
             │                 │   Format: `left = dfs(root.left); right = dfs(root.right); return combine(left, right)`
             │                 │   (Examples: Max Depth LC #104, Diameter LC #543, Balanced Tree LC #110, LCA LC #236)
             │                 │
             │                 └── TOP-DOWN (Preorder / Accumulator Passing):
             │                     Parent node passes a constraint, running sum, or path down to children.
             │                     Format: `if valid: dfs(root.left, state + val); dfs(root.right, state + val)`
             │                     (Examples: Path Sum LC #112, Invert Tree LC #226)
====================================================================================================
```

---

## 📊 U4: Invariant & Complexity Target Matrix

| Problem Archetype | Algorithm / Pattern | Time Target | Space Target (Balanced) | Space Target (Skewed) |
| :--- | :--- | :--- | :--- | :--- |
| **Tree Traversal (DFS)** | Inorder / Preorder / Postorder | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Level-Order (BFS)** | FIFO Queue (`deque`) | $\mathcal{O}(N)$ | $\mathcal{O}(W) = \mathcal{O}(N/2)$ queue | $\mathcal{O}(1)$ queue |
| **Tree Height / Depth** | Bottom-up Postorder | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Tree Inversion** | Preorder / Postorder Pointer Swap | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Tree Diameter** | Postorder + Global Best Tracker | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Balanced Tree (AVL)** | Bottom-up Sentinel (-1) Exit | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Validate BST** | Range Bounding $(-\infty < V < \infty)$ | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **BST Search / Insert** | Binary Subtree Pruning | $\mathcal{O}(H) = \mathcal{O}(\log N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ worst |
| **LCA in Binary Tree** | Postorder Dual-Flag bubbling | $\mathcal{O}(N)$ | $\mathcal{O}(\log N)$ call stack | $\mathcal{O}(N)$ call stack |
| **Tree Reconstruction** | Dual-Array Partitioning & Preorder Cursor | $\mathcal{O}(N)$ | $\mathcal{O}(N)$ map + $\mathcal{O}(\log N)$ stack | $\mathcal{O}(N)$ map + $\mathcal{O}(N)$ stack |
| **Tree Serialization** | Preorder / BFS delimiter encoding | $\mathcal{O}(N)$ | $\mathcal{O}(N)$ string buffer | $\mathcal{O}(N)$ string buffer |

---

## 👁️ U5: Cross-Cutting Visual Anatomy of a Tree

```text
Title: Binary Tree Node Structure & Memory Representation
========================================================================================
                                     ┌─────────────┐
                                     │  val: 10    │  ◄── Root Node (Level 0)
                                     │ left │ right│
                                     └───┬───────┬─┘
                          ┌──────────────┘       └──────────────┐
                          ▼                                     ▼
                   ┌─────────────┐                       ┌─────────────┐
                   │  val: 5     │                       │  val: 15    │  ◄── Level 1
                   │ left │ right│                       │ left │ right│
                   └───┬───────┬─┘                       └───┬───────┬─┘
             ┌─────────┘       └─────────┐         ┌─────────┘       └─────────┐
             ▼                           ▼         ▼                           ▼
      ┌─────────────┐                  [None]   [None]                  ┌─────────────┐
      │  val: 2     │ (Leaf Node)                                       │  val: 20    │ (Leaf Node)
      │ left │ right│                                                   │ left │ right│
      └───┬───────┬─┘                                                   └───┬───────┬─┘
          ▼       ▼                                                         ▼       ▼
        [None]  [None]                                                    [None]  [None]
========================================================================================
```

---

## 🔬 U6: Python Memory Reality & Call Stack Execution

### 1. The `TreeNode` Class Blueprint in Python
In Python, trees are built by linking object instances in heap memory via references:
```python
class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val: int = val
        self.left: TreeNode | None = left
        self.right: TreeNode | None = right
```

### 2. The Call Stack Mechanics of DFS
When a recursive function `dfs(node)` runs:
* Each call pushes a new **stack frame** containing local variables and return addresses.
* For a **balanced binary tree** of $N$ nodes, height is $H = \log_2 N$. Stack space is $\mathcal{O}(\log N)$.
* For a **degenerate (skewed) tree** (a linked list shape like `1 ──► 2 ──► 3`), height is $H = N$. Stack space degrades to $\mathcal{O}(N)$.
* Python's default stack recursion limit is `1000` (`sys.getrecursionlimit()`). Deep trees require iterative solutions or stack elevation (`sys.setrecursionlimit(200_000)`).

---

## ⚠️ U7: Pitfalls & Anti-Patterns Archive

```text
Title: Universal Tree Failure Modes & Invariant Traps

1. The Missing Base Case Trap:
   - Mistake: Forgetting `if not root: return 0` (or `None`).
   - Why it fails: Reaching a leaf node attempts `leaf.left.val`, raising `AttributeError: 'NoneType' object has no attribute 'val'`.
   - Invariant: ALWAYS place the base case at line 1 of every recursive helper.

2. The Local BST Validation Trap:
   - Mistake: Checking only `node.left.val < node.val < node.right.val`.
   - Why it fails: Validating only direct children misses deep violations! A node in the left subtree could have a right grandchild that is larger than the root!
   - Invariant: A BST node must be bounded by global boundaries: `lower < node.val < upper`.

3. The BFS Level Loop Omission:
   - Mistake: Writing `while queue: node = queue.popleft()` without freezing `len(queue)`.
   - Why it fails: Flattens nodes into a continuous stream, losing track of depth/level boundaries.
   - Invariant: Always capture `for _ in range(len(queue)):` to process one full layer per iteration.

4. Global State Leakage Across Test Runs:
   - Mistake: Using a class-level variable `self.max_diameter = 0` without resetting it in `__init__` or passing an accumulator.
   - Why it fails: Stateful accumulation across multiple consecutive test cases corrupts subsequent outputs.
```

---

## 🎯 U8: Strategic SDE Interview Playbook

When given ANY Tree problem in an interview, ask these **4 Architectural Questions** before writing a single line of code:

1. **What does the current node need from its children?**
   * *Height/Depth?* Left height and right height.
   * *Existence?* Did left child or right child find the target?
2. **What does the current node return to its parent?**
   * Return a calculated scalar (e.g. `1 + max(left, right)`) or a boolean flag.
3. **What work does the current node do for itself?**
   * Check if `left + right` beats the global maximum path/diameter.
4. **What is the base case?**
   * When `root is None`, what is the identity value? ($0$ for sum/depth, `True` for balanced, `None` for node lookup).
