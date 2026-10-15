# 🔍 Variation 1: Search in a Binary Search Tree (Branch Elimination & Pointer Walk)

> **Core Identity:** Locating a target node within a Binary Search Tree by exploiting the fundamental ordering property ($L < \text{Root} < R$) to eliminate 50% of the remaining search space at every step. Solved in optimal $\mathcal{O}(H)$ time and strict $\mathcal{O}(1)$ auxiliary space using an iterative pointer walk.  
> **Master Anchor Problem:** [LeetCode #700 (Search in a Binary Search Tree)](../../code/binary_search_tree/09_lc700_search_in_bst.py) 🟢 Accepted.  
> **Related Variations:** [Variation 02: Validate BST](02_bst_invariants_and_validation.md), [Variation 03: Lowest Common Ancestor](03_lowest_common_ancestor_lca.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Search in a Binary Search Tree (LeetCode 700)](https://youtu.be/K5xQKAxKGvI)** — Visual breakdown comparing iterative $\mathcal{O}(1)$ space vs recursive $\mathcal{O}(H)$ call stack.
- 🎥 **[Abdul Bari — Binary Search Tree Operations (Search, Insert, Delete)](https://youtu.be/cySVml6e_Fc)** — Theoretical derivation of the BST ordering axiom and logarithmic branch elimination.
- 🎥 **[Striver — Search in a Binary Search Tree](https://youtu.be/KcNt6v_56cc)** — Clean pointer traversal mechanics and edge cases.

---

## 🌍 1. Physical Metaphors: The Highway Fork Signpost & The Dictionary Thumb-Index

### A. The Highway Fork Signpost
Imagine driving south along an interstate highway looking for Exit `2`:
* You arrive at a major interchange fork (**Root = 4**).
* An overhead electronic signpost reads:
  * *"Exits $< 4$ take the LEFT ramp."*
  * *"Exits $> 4$ take the RIGHT ramp."*
* Because $2 < 4$, you take the left ramp and completely ignore the entire right highway system.
* You never explore both paths; at every single fork, you discard 50% of the remaining road network.

```text
Title: Binary Search Branch Elimination at Highway Fork

                         [ 4 ]  <-- Signpost: Target is 2
                        /     \
       (Take Left) ──►[ 2 ]   [ 7 ]◄── (Discarded entirely!)
                     /   \
                   [ 1 ] [ 3 ]
```

### B. Production Reality & Use Cases
1. **Database B-Tree Index Lookups:** Storage engines like **PostgreSQL** and **MySQL InnoDB** navigate primary key B-Tree index pages using this exact ordering logic, resolving rows in $\approx 3$ page reads across billions of records.
2. **Linux Completely Fair Scheduler (CFS):** The Linux kernel stores runnable tasks in a self-balancing Red-Black BST keyed by `vruntime`, instantly retrieving the task with minimum runtime in $\mathcal{O}(\log N)$.
3. **C++ Standard Library Maps & Sets:** `std::set::find()` executes this branch elimination walk directly over memory-allocated tree nodes.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. The BST Ordering Axiom:
For every node `curr` in the tree:
$$\forall x \in \text{Left Subtree}(curr), \quad x.\text{val} < curr.\text{val}$$
$$\forall y \in \text{Right Subtree}(curr), \quad y.\text{val} > curr.\text{val}$$
Duplicate keys are not permitted in standard LeetCode BST problems.

### 2. The 3-Way Branch Elimination Law:
At each iteration:
* **Match:** `val == curr.val` $\implies$ Target located! Return `curr` immediately.
* **Left Divergence:** `val < curr.val` $\implies$ The target cannot exist in the right subtree. Discard the right branch and step `curr = curr.left`.
* **Right Divergence:** `val > curr.val` $\implies$ The target cannot exist in the left subtree. Discard the left branch and step `curr = curr.right`.
* **Exhaustion:** `curr is None` $\implies$ Reached a dead-end without finding the target. Return `None`.

### 3. Iterative Walk vs Recursive DFS:
* **Recursive DFS:** Natural to write, but allocates $\mathcal{O}(H)$ call stack frames on the C-stack.
* **Iterative Pointer Walk:** Reassigns a single reference pointer `curr = curr.left/right` inside a `while curr:` loop, consuming strict $\mathcal{O}(1)$ auxiliary space and eliminating stack overflow risk.

---

## 👁️ 3. Visual Execution Models & State Transition Traces

### A. Search Trace on `[4, 2, 7, 1, 3]` with Target `val = 2`:
```text
Title: Step-by-Step BST Pointer Walk

Step 0: curr points to Root [4].
        Compare: target (2) < curr.val (4)
        Action:  Step left. Discard right branch [7].

Step 1: curr points to Node [2].
        Compare: target (2) == curr.val (2)
        Action:  MATCH FOUND!
        Return:  Subtree rooted at Node [2]:
                 [ 2 ]
                /     \
              [ 1 ]   [ 3 ]
```

### B. Complete State Trace Table Across Benchmark Scenarios:

| Scenario | Input BST | Target | Pointer Steps Taken | Subtree Pruned | Verdict / Returned Subtree |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Case 1: Left Subtree** | `[4, 2, 7, 1, 3]` | `2` | `4` $\rightarrow$ `2` | Right branch `[7]` | `[2, 1, 3]` |
| **Case 2: Not Found** | `[4, 2, 7, 1, 3]` | `5` | `4` $\rightarrow$ `7` $\rightarrow$ `None` | Subtrees `[2, 1, 3]` | `None` (`[]`) |
| **Case 3: Root Target** | `[4, 2, 7, 1, 3]` | `4` | `4` (Immediate match) | None | `[4, 2, 7, 1, 3]` |
| **Case 4: Leaf Target** | `[4, 2, 7, 1, 3]` | `3` | `4` $\rightarrow$ `2` $\rightarrow$ `3` | Branches `[7]` and `[1]` | `[3]` |
| **Case 5: Skewed Chain** | `[1, N, 2, N, 3, N, 4]` | `3` | `1` $\rightarrow$ `2` $\rightarrow$ `3` | None | `[3, None, 4]` |

---

## 🐍 4. Code Implementations

### Paradigm 1: Iterative Pointer Walk (The Accepted Learner Solution — Optimal)
```python
from typing import Optional

class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        curr = root
        result: TreeNode | None = None

        while curr:
            if val == curr.val:
                result = curr
                break
            elif val < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        return result
```

### Paradigm 2: Self-Similar Recursive DFS
```python
from typing import Optional

class SolutionRecursive:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root or root.val == val:
            return root

        if val < root.val:
            return self.searchBST(root.left, val)
        else:
            return self.searchBST(root.right, val)
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During BST Search Practice

1. The Exhaustive DFS Search Fallacy (Forgetting the BST Axiom):
   - Mistake: Searching BOTH subtrees:
     `return self.searchBST(root.left, val) or self.searchBST(root.right, val)`
   - Why it fails: Treats a BST like a general unordered binary tree. This examines O(N) nodes
     instead of O(log N), completely defeating the architectural purpose of a binary search tree.
   - Correct Invariant: The BST property is a highway signpost. ALWAYS choose EXACTLY ONE branch
     based on comparing `val` with `curr.val`.

2. The Call Stack Space Trap (Recursion Overhead):
   - Mistake: Relying on recursion when an iterative loop is trivial to implement.
   - Why it fails: Python has a default recursion limit of 1000 frames. For a deeply skewed
     degenerate BST of 5000 nodes (within LC constraints), recursion triggers a
     `RecursionError: maximum recursion depth exceeded`.
   - Correct Invariant: Use the iterative `while curr:` loop which operates in strict O(1) space.

3. Returning Scalar Value instead of Subtree Node:
   - Mistake: Writing `return curr.val` or `return True`.
   - Why it fails: LeetCode #700 requires returning the actual `TreeNode` reference so the caller
     can access the entire subtree rooted at that node.
   - Correct Invariant: Return the node object reference `curr` itself (or `None`).
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(H)$ where $H$ is the height of the BST.
  - In a balanced BST, $H = \mathcal{O}(\log N)$. For $N = 5000$, $\approx 13$ comparisons!
  - In a degenerate skewed BST (resembling a linked list), $H = \mathcal{O}(N)$ worst-case.
- **Space Complexity:**
  - **Iterative Approach:** $\mathcal{O}(1)$ auxiliary space. Only a single pointer `curr` is maintained in memory.
  - **Recursive Approach:** $\mathcal{O}(H)$ auxiliary space for call stack frames.
