# 🌲 Variation 1: Depth-First Search (DFS) — Preorder, Inorder, Postorder (Recursive & Iterative)

> **Core Identity:** Traversing hierarchical node networks down to the deepest leaves before backtracking. Explores the duality between recursive OS call-stack execution and manual iterative stack simulation (the Left-Spine Walk).  
> **Master Anchor Problems:** [LeetCode #94 (Binary Tree Inorder Traversal)](../../code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py) 🟢 Accepted, LeetCode #144 (Preorder) ⏳ Planned, LeetCode #145 (Postorder) ⏳ Planned.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Binary Tree Inorder Traversal (LeetCode 94)](https://youtu.be/g_S5WuasWUE)** — Deep dive into the iterative stack simulation mimicking recursion.
- 🎥 **[Striver — Iterative Inorder Traversal in Binary Tree](https://youtu.be/lxTGsVXjwvM)** — State transitions of the explicit auxiliary stack.
- 🎥 **[Abdul Bari — Tree Traversals (Inorder, Preorder, Postorder)](https://youtu.be/4_UFgu8q9jM)** — Mathematical proof of LIFO call stack frames.

---

## 🌍 1. Physical Metaphor: The Speleologist (Cave Explorer) with Anchor Pitons
Imagine descending a deep, uncharted cave system:
* You always drill down the leftmost vertical drop as deep as you can go (**Phase 1: Left Spine Walk**).
* At every ledge, you drive a steel piton into the wall and clip into your safety rope (**Pushing onto the Stack**). You cannot explore further without anchoring yourself.
* When you hit a dead-end floor (`current is None`), your rope halts.
* You unclip from the lowest piton and survey the cavern room (**Phase 2: Pop & Record**).
* Then you turn around and inspect the side cavern to your right (**Phase 3: Right Handoff**).
* If there is no right cavern (`current.right is None`), you unclip from the next piton above you on the main line!

---

## ⚡ 2. The Core Algorithmic Invariants

### A. The 3 Visit Timings in Recursive DFS
1. **Preorder Invariant ($Root \to Left \to Right$):** Record the node upon entry into its stack frame before descending.
2. **Inorder Invariant ($Left \to Root \to Right$):** Record the node after its left subtree frame has popped, but before descending right. For a BST, this yields strictly ascending values.
3. **Postorder Invariant ($Left \to Right \to Root$):** Record the node on frame exit, only after both child frames have completely popped.

### B. The Iterative Stack Invariant (The Left-Spine Walk)
To eliminate recursion and avoid Python stack overflow (`sys.getrecursionlimit()`), we manually simulate the CPU call stack using an explicit list `stack = []`:
1. **The Loop Condition (`while current or stack:`):**
   * Loop continues as long as there is an unvisited subtree (`current is not None`) OR pending ancestor frames waiting to be processed (`len(stack) > 0`).
2. **The 3-Phase State Machine:**
   * **Phase 1 (Drill Left):** `while current: stack.append(current); current = current.left`
   * **Phase 2 (Pop & Record):** `current = stack.pop(); result.append(current.val)`
   * **Phase 3 (Right Handoff):** `current = current.right`

---

## 👁️ 3. Visual Execution Models & State Transition Table

### Tree Topology for Trace:
```text
         [ 1 ]
        /     \
     [ 2 ]   [ 3 ]
     /   \
   [4]   [5]
```

### Complete Iterative Inorder State Transition Table:
| Step | `current` at start | Stack Contents (Bottom $\to$ Top) | Action Taken | `result` Accumulator |
| :---: | :---: | :---: | :--- | :--- |
| **0** | `Node(1)` | `[]` | Enter outer loop. Drill left spine. | `[]` |
| **1** | `None` | `[1, 2, 4]` | Left spine exhausted. Pop `Node(4)`. | `[4]` |
| **2** | `None` (4.right) | `[1, 2]` | `current` is None, stack has items! Pop `Node(2)`. | `[4, 2]` |
| **3** | `Node(5)` (2.right)| `[1]` | `current` is Node(5). Drill left spine. | `[4, 2]` |
| **4** | `None` (5.left) | `[1, 5]` | Left spine exhausted. Pop `Node(5)`. | `[4, 2, 5]` |
| **5** | `None` (5.right) | `[1]` | `current` is None. Pop `Node(1)`. | `[4, 2, 5, 1]` |
| **6** | `Node(3)` (1.right)| `[]` | `current` is Node(3). Drill left spine. | `[4, 2, 5, 1]` |
| **7** | `None` (3.left) | `[3]` | Left spine exhausted. Pop `Node(3)`. | `[4, 2, 5, 1, 3]` |
| **8** | `None` (3.right) | `[]` | `current` is None AND stack is empty. **TERMINATE.** | `[4, 2, 5, 1, 3]` |

---

## 🐍 4. Code Implementation (The 3 Execution Paradigms)

### Paradigm 1: Recursive DFS with Shared Accumulator
```python
class SolutionRecursive:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result: list[int] = []

        def dfs(curr: TreeNode | None) -> None:
            if not curr:
                return
            dfs(curr.left)           # 1. Left
            result.append(curr.val)  # 2. Node
            dfs(curr.right)          # 3. Right

        dfs(root)
        return result
```

### Paradigm 2: Iterative Explicit Stack Simulation (The Left-Spine Walk)
```python
class SolutionIterative:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result: list[int] = []
        stack: list[TreeNode] = []
        current: TreeNode | None = root

        # Loop runs while work remains:
        # 1. current is not None: we have a new subtree to descend into.
        # 2. stack is not empty: we have pending ancestors to pop and record.
        while current or stack:
            # PHASE 1: Walk the entire LEFT spine.
            # Push every node to the stack (mimics CPU pushing call frames).
            while current:
                stack.append(current)
                current = current.left

            # PHASE 2: Left wing is exhausted. Top of stack is the node
            # whose entire left subtree is finished. Time to process it!
            current = stack.pop()
            result.append(current.val)

            # PHASE 3: Hand off to right subtree.
            # If current.right is None, next iteration skips Phase 1 and pops parent.
            current = current.right

        return result
```

### Paradigm 3: Advanced Python Generator Coroutines (PEP 380 Lazy Streaming)

```python
class SolutionGenerator:
    def _inorder_gen(self, curr: TreeNode | None):
        """
        Inorder Streaming Coroutine (Left -> Node -> Right).
        Suspends the generator frame on the heap. Values are yielded on-demand
        without upfront O(N) intermediate list allocation.
        """
        if not curr:
            return
        yield from self._inorder_gen(curr.left)   # 1. Left subtree stream
        yield curr.val                            # 2. Yield Current value
        yield from self._inorder_gen(curr.right)  # 3. Right subtree stream

    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        return list(self._inorder_gen(root))
```

#### Preorder and Postorder Generator Formulations:
```python
# PREORDER (NLR): Yield on frame entry before descending
def preorder_gen(curr: TreeNode | None):
    if not curr:
        return
    yield curr.val                             # 1. Node
    yield from preorder_gen(curr.left)         # 2. Left
    yield from preorder_gen(curr.right)        # 3. Right

# POSTORDER (LRN): Yield on frame exit after both subtrees finish
def postorder_gen(curr: TreeNode | None):
    if not curr:
        return
    yield from postorder_gen(curr.left)        # 1. Left
    yield from postorder_gen(curr.right)       # 2. Right
    yield curr.val                             # 3. Node
```

#### 🧠 Why Generators Model LIFO DFS Naturally:
* **Heap Frame Suspension:** Each invocation creates a `generator` object whose local state lives in heap-allocated `PyFrameObject` memory.
* **Control Delegation:** `yield from subgen` pauses the parent frame and delegates streaming control directly to the child.
* **Lazy Evaluation:** Memory overhead is $\mathcal{O}(H)$ for the suspended frame chain, but intermediate storage is $\mathcal{O}(1)$ per yielded element until collected.

---

## 🔬 5. Hardware Reality: Call Stack vs Explicit Heap Stack

```text
Title: Call Stack Frame vs Explicit Python List Stack

1. Recursive Call Stack (OS Managed):
   - Memory Region: Thread Execution Stack (typically 8MB limit on Linux).
   - Cost: Each frame carries function pointers, CPU registers, local scope (~128 bytes).
   - Risk: Deep skewed tree (N = 10,000) causes `RecursionError: maximum recursion depth exceeded`.

2. Iterative Explicit Stack (Heap Allocated):
   - Memory Region: Process Heap Memory (gigabytes available).
   - Cost: Python list of pointer references (~8 bytes per pointer).
   - Safety: Handles skewed trees with 1,000,000 nodes without crashing.
```

---

## ⚠️ 6. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Inorder Traversal Practice (LC #94)

1. The Single-Condition While Loop Trap:
   - Mistake: Writing `while stack:` instead of `while current or stack:`.
   - Why it fails: At the very beginning, `stack` is empty! The loop never starts.
     Also, when ascending from a left child to root, the stack might momentarily empty while
     `current.right` still holds an entire right subtree!
   - Correct: `while current or stack:` guarantees continuation if either an active node or
     a pending ancestor exists.

2. Immediate Left Re-Push in Iterative Loop:
   - Mistake: Popping `current = stack.pop()` and immediately calling `current = current.left`.
   - Why it fails: Causes an infinite loop re-pushing the left subtree that was just completed.
   - Correct: After pop and record, hand off to the RIGHT: `current = current.right`.

3. The List Concatenation Overhead (O(N^2) Space Churn):
   - Mistake: Writing `return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)`.
   - Why it fails: Python creates new intermediate list copies on every single stack frame, converting an
     O(N) operation into an O(N^2) memory bottleneck.
   - Correct: Pass a single mutable list reference (`running_source`) or append to a local accumulator.
```
