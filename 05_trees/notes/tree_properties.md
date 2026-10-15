# 📏 Tree Structural Properties War Chest — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any structural tree problem, identify whether it requires pure scalar return (Max Depth), dual responsibility tracking (Diameter), sentinel early-exit (Balanced Tree), or twin mirror reflection (Symmetry), and write the clean $\mathcal{O}(N)$ postorder/preorder solution from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Unlike simple node value retrieval, computing **tree properties** requires evaluating geometric dimensions. Because a parent cannot know its own structural dimensions (height, diameter, balance) until its subtrees have been measured, information flows **from the leaves upward to the root**:

* **The Corporate Reporting Ladder (Bottom-Up Postorder):**
  Imagine a CEO asking division heads for the longest reporting chain. Each manager asks their team leads, who ask individual contributors. Empty subtrees report `0`. Each parent computes its property by taking the maximum reported by its children plus `1` for itself:
  $$\text{Height}(\text{node}) = 1 + \max(\text{Height}(\text{node.left}), \text{Height}(\text{node.right}))$$
* **The Global Tracker vs Return Value Duality (Diameter):**
  A parent returns **Height** to its own parent caller, but internally checks if the path through its own left and right children sets a new global record for **Diameter** ($\text{left\_h} + \text{right\_h}$).

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Bottom-Up Height** | `get_height(curr)` | Computes longest path to leaf | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | `1 + max(dfs(l), dfs(r))` |
| **Diameter Update** | `update_diameter()` | Evaluates turning point path | $\mathcal{O}(1)$ per node | `max_d = max(max_d, l + r)` |
| **Sentinel Short-Circuit**| `check_balance()` | Bubbles error code if delta $> 1$ | $\mathcal{O}(N)$ time worst-case | `if l == -1 or r == -1: return -1` |
| **Child Pointer Swap** | `invert_tree()` | Swaps left and right pointers | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | `curr.left, curr.right = curr.right, curr.left` |
| **Mirror Invariant** | `is_mirror(t1, t2)` | Compares symmetric reflection | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | `t1.val == t2.val and is_m(t1.l, t2.r)` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Domain 2 Structural Properties Archetype Progression
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 4: Sentinel Balance]
   │                                                    Early-Exit Pruning (-1 Codec)
   │                                                              (LC #110 🟢)
   │                                                                  ▲
   │                                [Archetype 3: Dual Responsibility]│
   │                              Return Height, Update Diameter      │
   │                                           (LC #543 🟢)           │
   │                                                ▲                 │
   │       [Archetype 2: Pointer Inversion & Mirror]│                 │
   │       Top-Down Pointer Swap & Mirror Equality  │                 │
   │                 (LC #226 🟢, LC #101 🟢)       │                 │
   │                         ▲                      │                 │
   │  [Archetype 1: Pure Scalar Divide & Conquer]   │                 │
   │  Maximum Depth (Bottom-Up Postorder)           │                 │
   │                    (LC #104 🟢)                │                 │
   │                         ▲                      │                 │
   └─────────────────────────┴──────────────────────┴─────────────────┴─────────────────►
                          Phase 1                Phase 2           Phase 3
                        (Scalar DFS)            (Tracking)        (Sentinel)
========================================================================================
```

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Structural Properties 30-Second Archetype Decision Tree
====================================================================================================
What structural property does the problem ask you to compute or verify?
 ├── Maximum Depth / Height of Tree?
 │    └── Archetype 1: Scalar Postorder Divide & Conquer (LC #104 🟢)
 │         └── Formula: `return 1 + max(dfs(node.left), dfs(node.right))` (Base: `if not node: return 0`)
 │
 ├── Longest path between ANY two nodes (path may not pass through root)?
 │    └── Archetype 3: Dual Responsibility Pattern (LC #543 🟢)
 │         └── Return scalar `Height` to parent; update `max_diameter = max(max_diameter, left + right)`.
 │
 ├── Is tree height balanced (|height(left) - height(right)| <= 1 at every node)?
 │    └── Archetype 4: Sentinel Bottom-Up Early Exit (LC #110 🟢)
 │         └── Return `-1` as error sentinel as soon as any subtree is unbalanced; avoid O(N^2) double recursion!
 │
 └── Inverting a tree or checking for symmetric reflection?
      ├── Inverting: Archetype 2A (LC #226 🟢) ──► `node.left, node.right = node.right, node.left`
      └── Symmetry:  Archetype 2B (LC #101 ⏳) ──► Dual-pointer `is_mirror(t1.left, t2.right)`
====================================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Complexity Target | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1. Scalar Divide & Conquer** | "Maximum depth", "Height of tree" | Postorder bottom-up return: $1 + \max(L, R)$ | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | LC #104 🟢 Accepted |
| **2. Pointer Inversion & Mirror**| "Invert", "Flip", "Symmetric", "Mirror" | Swap pointers on entry/exit; twin-pointer reflection check | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | LC #226 🟢 Accepted, LC #101 ⏳ |
| **3. Dual Responsibility** | "Diameter", "Longest path between nodes" | Helper returns `Height`, updates global `Diameter = L + R` | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | LC #543 🟢 Accepted |
| **4. Sentinel Early-Exit** | "Balanced binary tree", "Height-balanced" | Return `-1` immediately if $|L - R| > 1$; short-circuits | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ space | LC #110 🟢 Accepted |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### 1. Maximum Depth Invariant (The Pure Divide & Conquer Way)
$$\text{Depth}(\text{curr}) = \begin{cases} 0 & \text{if curr is None} \\ 1 + \max(\text{Depth}(\text{curr.left}), \text{Depth}(\text{curr.right})) & \text{otherwise} \end{cases}$$

### 2. Diameter Invariant (The Turning Point Way)
$$\text{Local Diameter}(\text{curr}) = \text{Height}(\text{curr.left}) + \text{Height}(\text{curr.right})$$
$$\text{Global Diameter} = \max_{\text{all } u \in T} (\text{Local Diameter}(u))$$

### 3. Balanced Tree Sentinel Invariant (The Early-Exit Way)
$$\text{Check}(\text{curr}) = \begin{cases} -1 & \text{if } \text{left} = -1 \text{ or } \text{right} = -1 \text{ or } |\text{left} - \text{right}| > 1 \\ 1 + \max(\text{left}, \text{right}) & \text{otherwise} \end{cases}$$

---

## 🔄 7. Canonical State Machine / Invariant Steps

```text
Title: Universal Bottom-Up Execution Cycle
========================================================================================
1. Base Check:        if not node: return base_value (0 or True)
2. Left Descent:      left_metric = dfs(node.left)
3. Right Descent:     right_metric = dfs(node.right)
4. Local Computation: Evaluate invariants (e.g. check balance, update diameter tracker)
5. Upward Bubble:     return 1 + max(left_metric, right_metric)
========================================================================================
```

---

## 🛡️ 8. Universal Edge-Case Playbook

| Edge Case | Topology Description | Expected Behavior | Handling Code |
| :--- | :--- | :--- | :--- |
| **Empty Tree** | `root is None` | Depth = 0, Diameter = 0, Balanced = True | `if not root: return 0` |
| **Single Node** | `TreeNode(val)` with no children | Depth = 1, Diameter = 0, Balanced = True | $1 + \max(0, 0) = 1$ |
| **Skewed Chain** | Like a linked list ($N$ nodes) | Depth = $N$, Diameter = $N - 1$ | Unwinds $\mathcal{O}(N)$ stack |
| **Lopsided Tree** | Left height 10, right height 1 | Diameter inside left branch without root | Global tracker checks every node |

---

## 💻 9. Code Blueprints & Dual Paradigms

### Blueprint 1: Maximum Depth of Binary Tree (LC #104 🟢 — 3 Paradigms)

#### Paradigm 1A: Direct Self-Recursive Postorder
```python
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
```

#### Paradigm 1B: Manual Explicit LIFO Stack (Heap Memory Allocation)
```python
class SolutionManualStack:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        stack: list[tuple[TreeNode, int]] = [(root, 1)]
        max_d = 0
        while stack:
            curr, depth = stack.pop()
            max_d = max(max_d, depth)
            if curr.right:
                stack.append((curr.right, depth + 1))
            if curr.left:
                stack.append((curr.left, depth + 1))
        return max_d
```

#### Paradigm 1C: Advanced Generator Coroutine (`yield from` Delegation)
```python
class SolutionGenerator:
    def _gen_depth(self, node: TreeNode | None):
        if not node:
            return 0
        left_d = yield from self._gen_depth(node.left)
        right_d = yield from self._gen_depth(node.right)
        return 1 + max(left_d, right_d)

    def maxDepth(self, root: TreeNode | None) -> int:
        gen = self._gen_depth(root)
        try:
            next(gen)
            return 0
        except StopIteration as e:
            return e.value
```

### Blueprint 2: Diameter of Binary Tree (LC #543 🟢 Accepted)
```python
class SolutionDiameter:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        max_diameter = 0

        def get_height(node: TreeNode | None) -> int:
            nonlocal max_diameter
            if not node:
                return 0
            left_h = get_height(node.left)
            right_h = get_height(node.right)
            max_diameter = max(max_diameter, left_h + right_h)
            return 1 + max(left_h, right_h)

        get_height(root)
        return max_diameter
```

### Blueprint 3: Balanced Binary Tree with Sentinel (LC #110 🟢 Accepted)
```python
class SolutionBalanced:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def check_height(node: TreeNode | None) -> int:
            if not node:
                return 0
            left_h = check_height(node.left)
            if left_h == -1:
                return -1  # Early exit: left is unbalanced
            right_h = check_height(node.right)
            if right_h == -1 or abs(left_h - right_h) > 1:
                return -1  # Mark unbalanced with sentinel
            return 1 + max(left_h, right_h)

        return check_height(root) != -1
```

### Blueprint 4: Symmetric Tree Dual-Pointer Mirror (LC #101 🟢 Accepted)
```python
class SolutionSymmetric:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        def is_mirror(t1: TreeNode | None, t2: TreeNode | None) -> bool:
            if not t1 and not t2:
                return True
            if not t1 or not t2:
                return False
            if t1.val != t2.val:
                return False
            return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)

        return is_mirror(root.left, root.right)
```

---

## 🔬 10. Hardware Reality & Memory Layout

* **Thread Stack Frame Pressure:** Every recursive step creates an activation record on the thread stack. A degenerate skewed tree with $N = 10^4$ consumes ~1.2MB of stack space and triggers `RecursionError`.
* **Generator Coroutine Frame Suspension:** Python generators (`PyGenObject`) allocate their execution frames (`PyFrameObject`) directly on the process heap. Delegation via `yield from` preserves local variable state across suspension points, providing LIFO evaluation semantics with heap-backed stack management.
* **Sentinel Pruning Efficiency:** In `isBalanced` (LC #110), returning `-1` cuts off the traversal of the remaining tree as soon as the first violation is found, avoiding unnecessary memory and CPU cycles.

---

## ⚠️ 11. Pitfall Archive & Failure Log

1. **The Double Recursion $\mathcal{O}(N^2)$ Trap in Balanced Tree:**
   Writing `abs(height(l) - height(r)) <= 1 and isBalanced(l) and isBalanced(r)` calls `height()` from every node, re-visiting subtrees repeatedly. Always combine height calculation and balance validation in a single bottom-up pass using the `-1` sentinel.
2. **Nodes vs Edges Count in Diameter:**
   LeetCode defines Diameter as the number of **edges** on the longest path. `edges = left_height + right_height`. If counting nodes, it would be `left_h + right_h + 1`.
3. **Assuming Diameter Passes Through Global Root:**
   Never assume `root` is the turning point. Always update a global or nonlocal variable at every internal node.
4. **The Intra-Node Sibling Trap in Symmetric Tree:**
   Comparing a node's left child directly with its own right child (`node.left.val == node.right.val`) incorrectly treats symmetry as sibling equality. Symmetry is a cross-tree reflection across the vertical center spine (`t1.left == t2.right` and `t1.right == t2.left`).

---

## 🏆 12. Problem Library & Mastery Tracker

| Problem | LeetCode ID | Difficulty | Archetype | Status | Solution Path |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Maximum Depth of Binary Tree** | LC #104 | Easy | Scalar Postorder | 🟢 Accepted | [`code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py`](../code/tree_properties/04_lc104_maximum_depth_of_binary_tree.py) |
| **Invert Binary Tree** | LC #226 | Easy | Pointer Inversion | 🟢 Accepted | [`code/tree_properties/05_lc226_invert_binary_tree.py`](../code/tree_properties/05_lc226_invert_binary_tree.py) |
| **Diameter of Binary Tree** | LC #543 | Easy | Dual Responsibility | 🟢 Accepted | [`code/tree_properties/06_lc543_diameter_of_binary_tree.py`](../code/tree_properties/06_lc543_diameter_of_binary_tree.py) |
| **Balanced Binary Tree** | LC #110 | Easy | Sentinel Early-Exit | 🟢 Accepted | [`code/tree_properties/07_lc110_balanced_binary_tree.py`](../code/tree_properties/07_lc110_balanced_binary_tree.py) |
| **Symmetric Tree** | LC #101 | Easy | Twin Mirror Check | 🟢 Accepted | [`code/tree_properties/08_lc101_symmetric_tree.py`](../code/tree_properties/08_lc101_symmetric_tree.py) |
