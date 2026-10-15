# 🧮 Tree Traversals Master War Chest — SDE Interview Taxonomy & 30s Decision Tree

> **Primary Objective:** Within 30 seconds of reading any tree traversal prompt, identify the exact archetype (DFS Recursive, Iterative Stack, or BFS Queue), state its state-machine invariant and "way", and execute the clean $\mathcal{O}(N)$ implementation from memory.

---

## 🧠 1. Core Mental Paradigm of the Domain

Unlike linear arrays traversed with a simple index pointer, a binary tree branches non-linearly: every node holds two paths (`left` and `right`).

* **The Speleologist with Piton Anchors (DFS / LIFO):**
  Imagine descending a deep cave. You drill straight down the leftmost chimney as deep as you can. At every ledge, you hammer a piton into the wall and anchor yourself (**Phase 1: Left Spine Walk on Stack**). When you hit a dead end, you unclip from the lowest piton, inspect the cavern floor (**Phase 2: Pop & Record**), and explore the right crevice (**Phase 3: Right Handoff**). Because the operating system executes recursion using a physical **LIFO Call Stack**, recursive DFS naturally behaves as this deep vertical plunge.
* **The Expanding Water Wavefront (BFS / FIFO):**
  Imagine dropping a stone into a still pool. The splash creates concentric rings that expand outward horizontally. Level 0 ripples out first, then Level 1, then Level 2. Because you must process older generations before younger generations can cut in line, BFS strictly requires a **FIFO Queue** (`collections.deque`).

---

## ⚙️ 2. Primitive Operations & Complexity Contract

| Operation | Formal Name | What It Does | Complexity Target | Python Equivalent |
| :--- | :--- | :--- | :--- | :--- |
| **Recursive DFS** | `dfs(node)` | Dives down left/right subtrees | $\mathcal{O}(N)$ time, $\mathcal{O}(H)$ stack | `dfs(node.left); dfs(node.right)` |
| **Left-Spine Push**| `stack.append(curr)`| Anchors pending ancestor nodes | $\mathcal{O}(1)$ amortized | `while curr: stack.append(curr); curr = curr.left` |
| **Ancestor Pop** | `curr = stack.pop()`| Resumes from nearest unfinished node| $\mathcal{O}(1)$ strict | `curr = stack.pop(); result.append(curr.val)` |
| **FIFO Enqueue** | `queue.append(child)`| Queues child for next horizontal level| $\mathcal{O}(1)$ amortized | `queue.append(node.left)` |
| **FIFO Dequeue** | `node = queue.popleft()`| Evicts oldest node at current level | $\mathcal{O}(1)$ strict | `node = queue.popleft()` |

---

## 📈 3. Archetype Difficulty & Progression

```text
Title: Tree Traversal Archetype Progression Curve
========================================================================================
Complexity
   ▲
   │                                                     [Archetype 4: Zigzag BFS]
   │                                                  Directional Alternation (Deque)
   │                                                             (LC #103 ⏳)
   │                                                                  ▲
   │                                [Archetype 3: Level-Order BFS]    │
   │                              Frozen Queue Snapshot (len(queue))  │
   │                                           (LC #102 ⏳)           │
   │                                                ▲                 │
   │       [Archetype 2: Iterative DFS Inorder]     │                 │
   │       Manual Stack Simulation (Left-Spine)     │                 │
   │                    (LC #94 🟢)                 │                 │
   │                         ▲                      │                 │
   │  [Archetype 1: Recursive DFS]                  │                 │
   │  Call Stack Timings (NLR, LNR, LRN)            │                 │
   │            (LC #94 🟢, LC #144, LC #145)       │                 │
   │                 ▲                              │                 │
   └─────────────────┴──────────────────────────────┴─────────────────┴─────────────────►
                  Phase 1                        Phase 2           Phase 3
               (Recursion)                   (Stack & Queue)     (Alternation)
               Gentle Slope                      Moderate            Steep
========================================================================================
```

### Strategic Progression Rationale:
1. **Phase 1: Recursive DFS (LC #94 🟢, LC #144, LC #145):** Establish the 3 visit timings (Preorder, Inorder, Postorder) and master the accumulator pattern.
2. **Phase 2: Iterative Stack & Queue (LC #94 🟢 Iterative, LC #102 ⏳):** Bridge Topic 3 to Topic 5. Convert recursion into the explicit Left-Spine Stack walk, and contrast with FIFO Queue Level-Order.
3. **Phase 3: Directional Deque Alternation (LC #103 ⏳):** Advance to bidirectional level extraction using deques.

---

## 🧭 4. 30-Second Decision Tree

```text
Title: Tree Traversal 30-Second Archetype Decision Tree
====================================================================================================
Do you need to process nodes level-by-level, horizontally, or find shortest paths?
 ├── YES ──► Use BREADTH-FIRST SEARCH (BFS) with `collections.deque`
 │           │
 │           ├── Standard horizontal layers (left-to-right)?
 │           │    └── Archetype 3: Level-Order BFS (LC #102) ──► Snapshot `level_size = len(queue)`
 │           │
 │           └── Alternating left-to-right and right-to-left layers?
 │                └── Archetype 4: Zigzag Level Order (LC #103) ──► Flag flip + reverse level list
 │
 └── NO  ──► Use DEPTH-FIRST SEARCH (DFS)
             │
             ├── Is recursion permitted without stack-overflow risk?
             │    ├── YES ──► Archetype 1: Recursive DFS (LC #94, LC #144, LC #145)
             │    │           - Preorder: NLR (Record on entry)
             │    │           - Inorder:  LNR (Record between children -> BST sorted!)
             │    │           - Postorder: LRN (Record on exit -> Bottom-up height)
             │    │
             │    └── NO (Deep tree or iterative interview follow-up) ──►
             │         Archetype 2: Iterative Inorder Left-Spine Walk (LC #94 Iterative)
             │         - Outer loop: `while current or stack:`
             │         - Phase 1: Drill left spine into `stack`
             │         - Phase 2: Pop, record, hand off to `current.right`
====================================================================================================
```

---

## ⚡ 5. Archetype Matrix

| Archetype | Trigger Keywords | Core Invariant & Mechanism | Requirement | Anchor Problems |
| :--- | :--- | :--- | :--- | :--- |
| **1. Recursive DFS** | "Traverse", "Inorder", "BST sorted" | LIFO Call stack; position of `append()` relative to recursion calls | Base case `if not node: return` | LC #94 🟢, LC #144, LC #145 |
| **2. Iterative Inorder**| "Without recursion", "O(1) recursion limit" | Explicit `stack = []`; Left-Spine walk while loop; pop and right handoff | `while current or stack:` | LC #94 🟢 (Iterative) |
| **3. Level-Order BFS** | "Level by level", "Row by row", "Tree views" | FIFO Queue (`deque`); Freeze `level_size = len(queue)` per layer | `from collections import deque` | LC #102 ⏳ |
| **4. Zigzag BFS** | "Alternating levels", "Spiral order" | Level-order queue with boolean flag `left_to_right` flipping each level | Deque / List reversal per layer | LC #103 ⏳ |

---

## 📐 6. Formula & Invariant Bank (The "Way")

### Archetype 1: Recursive Inorder (The Accumulator Way)
* **Mechanism:** Dive left recursively, record the current node upon return, then dive right.
* **The Recurrence Sequence:**
  $$\text{dfs}(\text{node.left}) \quad \longrightarrow \quad \text{result.append}(\text{node.val}) \quad \longrightarrow \quad \text{dfs}(\text{node.right})$$
* **Base Case:** `if curr is None: return`

### Archetype 2: Iterative Inorder (The Left-Spine Walk Way)
* **Mechanism:** Push nodes along the left spine to an explicit stack. When blocked by `None`, pop the top node (whose left subtree is done), record it, and hand off to its right child.
* **The 3-Phase State Machine:**
  $$\text{Phase 1 (Drill): } \text{while current: stack.append(current); current = current.left}$$
  $$\text{Phase 2 (Record): } \text{current = stack.pop(); result.append(current.val)}$$
  $$\text{Phase 3 (Handoff): } \text{current = current.right}$$
* **Loop Guard:** `while current or stack:`

### Archetype 3: Level-Order BFS (The Frozen Snapshot Way)
* **Mechanism:** Enqueue the root. In each outer iteration, measure queue length to process exactly one horizontal layer.
* **The Snapshot Equation:**
  $$\text{level\_size} = \text{len}(\text{queue}) \quad \implies \quad \text{iterate exactly } \text{level\_size times to pop current layer}$$

---

## 🐍 7. Code Templates

### Template 1: Recursive Inorder DFS (Accumulator Pattern)
```python
def inorder_recursive(root: TreeNode | None) -> list[int]:
    result: list[int] = []
    def dfs(curr: TreeNode | None) -> None:
        if not curr:
            return
        dfs(curr.left)           # 1. Left wing
        result.append(curr.val)  # 2. Process node
        dfs(curr.right)          # 3. Right wing
    dfs(root)
    return result
```

### Template 2: Iterative Inorder DFS (Explicit Stack Left-Spine Walk)
```python
def inorder_iterative(root: TreeNode | None) -> list[int]:
    result: list[int] = []
    stack: list[TreeNode] = []
    current: TreeNode | None = root

    while current or stack:
        # Phase 1: Drill down entire left spine
        while current:
            stack.append(current)
            current = current.left

        # Phase 2: Pop finished ancestor & record
        current = stack.pop()
        result.append(current.val)

        # Phase 3: Hand off to right subtree
        current = current.right

    return result
```

### Template 3: Advanced Python Generator Coroutines (PEP 380 Lazy Streaming)

```python
# Inorder Generator (LNR): Yields elements lazily without intermediate list
def inorder_gen(curr: TreeNode | None):
    if not curr:
        return
    yield from inorder_gen(curr.left)
    yield curr.val
    yield from inorder_gen(curr.right)

# Consuming into a list:
# result = list(inorder_gen(root))

# Preorder Generator (NLR): Yield on entry
def preorder_gen(curr: TreeNode | None):
    if not curr:
        return
    yield curr.val
    yield from preorder_gen(curr.left)
    yield from preorder_gen(curr.right)

# Postorder Generator (LRN): Yield on exit
def postorder_gen(curr: TreeNode | None):
    if not curr:
        return
    yield from postorder_gen(curr.left)
    yield from postorder_gen(curr.right)
    yield curr.val
```

### Template 4: Level-Order BFS (FIFO Queue with Frozen Snapshot)
```python
from collections import deque

def level_order_bfs(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []
    queue: deque[TreeNode] = deque([root])
    levels: list[list[int]] = []

    while queue:
        level_size = len(queue)  # FREEZE LEVEL BOUNDARY!
        current_level: list[int] = []
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(current_level)

    return levels
```

---

## 🔬 8. Python Memory Reality

```text
Title: Memory Layout Comparison: Call Stack vs Heap Stack vs Generator vs Deque

1. Recursive Call Stack (Thread Stack):
   - Memory location: OS Execution Thread Stack (rigid 8MB boundary).
   - Overhead: ~128 bytes per stack frame (registers, pointers, scope).
   - Crash Mode: RecursionError on trees deeper than 1000 nodes.

2. Iterative Explicit Stack (Process Heap):
   - Memory location: Python Dynamic Heap.
   - Overhead: ~8 bytes per pointer reference in `stack: list[TreeNode]`.
   - Durability: Safely handles trees of 1,000,000+ nodes.

3. Generator Coroutine Frame (Process Heap):
   - Memory location: Heap-allocated `PyFrameObject` via PEP 380 `yield from`.
   - Mechanics: Suspends state between child traversals without blocking C stack.
   - Performance: Zero intermediate list churn; yields elements on-demand.

4. BFS FIFO Queue (Double-Ended Queue):
   - Memory location: Block-linked fixed-size 64-element block arrays on heap.
   - Overhead: Strict O(1) amortized append and popleft operations.
   - Max Space: O(W) where W is maximum width (N/2 in complete binary tree).
   - Anti-Pattern: Never use `list.pop(0)` — it incurs O(N) memory shift!
```

---

## ⚠️ 9. Trap Archive

### 1. The Single-Condition While Loop Trap
* **Mistake:** Writing `while stack:` in the iterative inorder traversal.
* **Why It Fails:** At the very start, `stack` is empty, so the loop never enters! Also, when returning to root from a left subtree, the stack is momentarily empty while `current.right` still holds an entire right subtree.
* **10-Second Recall Fix:** Always write `while current or stack:`.

### 2. Immediate Left Re-Push in Iterative Loop
* **Mistake:** After popping `current = stack.pop()`, writing `current = current.left`.
* **Why It Fails:** Traps the CPU in an infinite cycle by re-exploring the left subtree that was just completed.
* **10-Second Recall Fix:** After pop and record, hand off to the right: `current = current.right`.

### 3. Dynamic BFS Queue Length Evaluation
* **Mistake:** Writing `while queue: for _ in range(len(queue)): node = queue.popleft(); queue.append(...)` in environments where `len(queue)` re-evaluates.
* **Why It Fails:** Adding children to `queue` mid-loop bleeds the next generation into the current level.
* **10-Second Recall Fix:** Capture `level_size = len(queue)` in a local variable before the inner loop.

### 4. O(N) Dequeue with Python `list.pop(0)`
* **Mistake:** Using `queue = [root]` and `queue.pop(0)`.
* **Why It Fails:** In Python, `list.pop(0)` shifts all remaining $N-1$ elements in memory, degrading total runtime to $\mathcal{O}(N^2)$ and causing TLE.
* **10-Second Recall Fix:** Always import `from collections import deque` and call `queue.popleft()`.

### 5. The Subtree Spatial Scrambling Trap in Zigzag
* **Mistake:** Attempting to reverse zigzag traversal by swapping child enqueuing order (`right` then `left`) in the main queue.
* **Why It Fails:** Swapping child enqueuing alters which parent's children enter the queue first, permanently corrupting the tree's spatial geometry for all subsequent generations.
* **10-Second Recall Fix:** The main queue is sacred ground truth. ALWAYS enqueue left then right. Apply direction reversal exclusively to the output level list (`same_level.reverse()`).

---

## 📚 10. Domain Problem Library

| # | Problem | LeetCode ID | Workspace File Link | Archetype | 1-Line Mental Model & Key Trap |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **01** | **Binary Tree Inorder Traversal** | LC #94 | [`01_lc94_binary_tree_inorder_traversal.py`](../code/tree_traversals/01_lc94_binary_tree_inorder_traversal.py) | Archetype 1 & 2 | Left-Spine stack walk; trap is list concatenation $\mathcal{O}(N^2)$ space churn. |
| **02** | **Binary Tree Level Order Traversal**| LC #102 | [`02_lc102_binary_tree_level_order_traversal.py`](../code/tree_traversals/02_lc102_binary_tree_level_order_traversal.py) 🟢 | Archetype 3 | FIFO queue with frozen `len(queue)` layer snapshot. |
| **03** | **Binary Tree Zigzag Level Order** | LC #103 | [`03_lc103_binary_tree_zigzag_level_order.py`](../code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py) 🟢 | Archetype 4 | Output inversion via level toggle; sacred FIFO queue order. |

---

## 📎 11. Variation Notes Directory

- 📘 **[`01_depth_first_search_dfs.md`](tree_traversals/01_depth_first_search_dfs.md):** Deep-dive into NLR, LNR, LRN visit points, the Speleologist physical metaphor, and the step-by-step state transition table for the Left-Spine Stack walk.
- 📗 **[`02_breadth_first_search_bfs.md`](tree_traversals/02_breadth_first_search_bfs.md):** The Water Wavefront physical metaphor, FIFO queue mechanics, and frozen level boundary isolation.
- ⚡ **[`03_zigzag_level_order.md`](tree_traversals/03_zigzag_level_order.md):** The Alternating Serpentine Wavefront, Zamboni metaphor, per-level toggle state machines, and output disentanglement.
