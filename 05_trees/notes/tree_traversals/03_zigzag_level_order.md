# ⚡ Variation 3: Binary Tree Zigzag Level Order Traversal (The Alternating Serpentine Wavefront)

> **Core Identity:** Sweeping horizontally across a binary tree level-by-level, alternating the readout direction between left-to-right and right-to-left across successive depth tiers. Solved in optimal $\mathcal{O}(N)$ time and $\mathcal{O}(W)$ auxiliary space by preserving the pure First-In, First-Out (FIFO) child-enqueuing order in the main traversal engine while isolating directional reversal strictly to the level value accumulator.  
> **Master Anchor Problem:** [LeetCode #103 (Binary Tree Zigzag Level Order Traversal)](../../code/tree_traversals/03_lc103_binary_tree_zigzag_level_order.py) 🟢 Accepted.  
> **Related Variations:** [Variation 02: Breadth-First Search (BFS)](02_breadth_first_search_bfs.md), [Variation 01: Depth-First Search (DFS)](01_depth_first_search_dfs.md).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Binary Tree Zigzag Level Order Traversal (LeetCode 103)](https://youtu.be/igbboQbiwqw)** — Complete walk-through contrasting double-ended queue insertion vs post-level array reversal.
- 🎥 **[Striver — Zig Zag Traversal of Binary Tree](https://youtu.be/3OXWEdlIGK4)** — Explains why the main queue must remain strictly FIFO left-to-right to prevent cross-subtree corruption.
- 🎥 **[Abdul Bari — Tree Traversals & Queue Mechanics](https://youtu.be/pcKY4hjDrxk)** — Foundational queue state machines for non-linear structures.

---

## 🌍 1. Physical Metaphors: The Zamboni & The 3D Printer Extruder

### A. The Zamboni on the Ice Rink
Imagine an ice-resurfacing Zamboni machine driving across an ice rink:
* It sweeps across **Row 0** from left to right ($\longrightarrow$).
* At the perimeter boards, it steps down to **Row 1** and sweeps from right to left ($\longleftarrow$).
* It steps down to **Row 2** and sweeps left to right ($\longrightarrow$).
* The ice rink's physical layout never shifts; only the machine's recording heading alternates on each pass.

```text
Title: Serpentine Zamboni Pass Across Tree Depth Tiers

Level 0 (L ──► R):               [ 1 ]                     ──► [ 1 ]
                                /     \
Level 1 (R ◄── L):           [ 2 ]   [ 3 ]                ──► [ 3, 2 ]
                            /   \     /   \
Level 2 (L ──► R):        [ 4 ] [ 5 ][ 6 ] [ 7 ]          ──► [ 4, 5, 6, 7 ]

Master Result: [ [1], [3, 2], [4, 5, 6, 7] ]
```

### B. Production Reality & Use Cases
1. **3D Printing & CNC G-Code:** Extruder printheads lay down filament in serpentine raster paths to minimize empty travel moves and eliminate mechanical motor backlash.
2. **Interlaced Video & Image Display:** Scanline render engines alternate rasterization sweeps to optimize frame-buffer cache locality.
3. **Agricultural Harvesting:** Autonomous combine harvesters follow boustrophedon curves across fields to avoid wide-radius turnaround delays at row boundaries.

---

## ⚡ 2. The Core Algorithmic Invariants

### 1. The Ground-Truth Queue Invariant (Sacred FIFO Enqueuing):
The primary traversal queue (`level_queue = deque([root])`) maintains the **spatial ground truth** of the tree.
It must **ALWAYS** pop from the front (`popleft()`) and append children left-then-right at the back:
```python
if curr_n.left:
    level_queue.append(curr_n.left)
if curr_n.right:
    level_queue.append(curr_n.right)
```
*Crucial Law:* Never modify child enqueuing order based on the zigzag direction! Altering how children enter the main queue scrambles which parent's branch enters first, permanently distorting descendants in all future tiers.

### 2. The Output Disentanglement Invariant:
Alternating direction is purely an **output representation concern**, NOT a traversal engine concern.
We collect values for the current tier, and apply directional formatting only to that tier's output bucket (`same_level`).

### 3. The Per-Level Toggle Cadence:
The direction toggle flag (`zig_zag_flag`) represents a property of the **entire depth tier**, not of an individual node.
The toggle operation (`zig_zag_flag = not zig_zag_flag`) must execute **strictly once per level**—outside the inner draining loop.

---

## 👁️ 3. Visual Execution Models & State Transition Traces

### A. The 2 Approaches for Directional Formatting:

```text
Title: Two Paradigms for Zigzag Value Collection

Approach 1: Post-Drain List Reversal (The Accepted Learner Solution)
   - Collect same_level = [2, 3] normally via same_level.append(curr_n.val).
   - If zig_zag_flag is True: same_level.reverse() -> [3, 2].
   - Optimal O(K) where K is level width.

Approach 2: Deque Double-Ended Insertion
   - same_level = deque()
   - If not zig_zag_flag: same_level.append(curr_n.val)      (Right push)
   - If zig_zag_flag:     same_level.appendleft(curr_n.val)  (Left push)
   - When done: result.append(list(same_level))
```

### B. Complete Step-by-Step State Trace on Case 4 `[1, 2, 3, 4, 5, 6, 7]`:

| Level | `zig_zag_flag` | Nodes Popped | Children Enqueued to Rear | Raw `same_level` | Post-Reversal `same_level` | `result` State |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | `False` | `[1]` | `[2, 3]` | `[1]` | `[1]` | `[[1]]` |
| **1** | `True` | `[2, 3]` | `[4, 5, 6, 7]` | `[2, 3]` | `[3, 2]` | `[[1], [3, 2]]` |
| **2** | `False` | `[4, 5, 6, 7]` | None | `[4, 5, 6, 7]` | `[4, 5, 6, 7]` | `[[1], [3, 2], [4, 5, 6, 7]]` |

---

## 🐍 4. Code Implementations

### Paradigm 1: In-Place List Reversal (The Accepted Learner Solution)
```python
from collections import deque
from typing import Optional

class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        if not root:
            return []

        result: list[list[int]] = []
        level_queue = deque([root])
        zig_zag_flag = False

        while level_queue:
            same_level: list[int] = []
            level_q_len = len(level_queue)

            for _ in range(level_q_len):
                curr_n = level_queue.popleft()
                same_level.append(curr_n.val)

                if curr_n.left:
                    level_queue.append(curr_n.left)
                if curr_n.right:
                    level_queue.append(curr_n.right)

            # Invert values strictly for the current tier
            if zig_zag_flag:
                same_level.reverse()

            # Toggle flag once per level
            zig_zag_flag = not zig_zag_flag
            result.append(same_level)

        return result
```

### Paradigm 2: Double-Ended Deque Accumulator
```python
from collections import deque
from typing import Optional

class SolutionDeque:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        if not root:
            return []

        result: list[list[int]] = []
        queue = deque([root])
        left_to_right = True

        while queue:
            level_size = len(queue)
            level_deque = deque()

            for _ in range(level_size):
                curr = queue.popleft()

                if left_to_right:
                    level_deque.append(curr.val)
                else:
                    level_deque.appendleft(curr.val)

                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)

            left_to_right = not left_to_right
            result.append(list(level_deque))

        return result
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Real Traps Encountered During Zigzag Level-Order Implementation

1. The Subtree Spatial Scrambling Trap (Mutating Main Queue Enqueue Order):
   - Mistake: Attempting to reverse level order by swapping how children enter the main queue:
     `if not zig_zag: queue.append(curr.right); queue.append(curr.left)`
   - Why it fails: Reversing child enqueuing swaps which PARENT's subtree enters the queue first!
     In Level 1, Node 3 (right parent) pushes its children [6, 7] into the queue BEFORE
     Node 2 (left parent) pushes [4, 5]. In Level 2, the queue order becomes [6, 7, 4, 5].
     The entire spatial geometry of the tree is corrupted across all subsequent generations!
   - Correct Invariant: The main BFS queue is sacred ground truth. ALWAYS enqueue curr.left
     then curr.right. Apply reversal ONLY to the output value accumulator (same_level).

2. The Per-Node vs Per-Level Toggle Trap:
   - Mistake: Placing `zig_zag_flag = not zig_zag_flag` INSIDE the `for _ in range(level_len)` loop.
   - Why it fails: The flag flips on every individual node instead of once per depth tier.
     If a level has 2 nodes, the flag flips on Node 1 and flips right back on Node 2,
     resetting to its original state and completely breaking the alternating cadence!
   - Correct Invariant: Place `zig_zag_flag = not zig_zag_flag` OUTSIDE the node loop,
     at the exact same indentation as `result.append(same_level)`.

3. The Output Disentanglement Breakthrough:
   - Breakthrough: Realizing that "traversal order" and "presentation order" are independent concerns.
     The computer traverses the physical nodes in strict FIFO left-to-right order to maintain
     correct pointer ancestry; the user interface simply flips the display list.
```

---

## ⏱️ 6. Complexity Benchmark

- **Time Complexity:** $\mathcal{O}(N)$ where $N$ is the total number of nodes in the binary tree.
  - Every node is pushed to and popped from the main queue exactly once: $\mathcal{O}(1)$ per node $\implies \mathcal{O}(N)$.
  - Reversing `same_level` takes $\mathcal{O}(K)$ where $K$ is the number of nodes at that specific level. Across all levels, $\sum K = N \implies \mathcal{O}(N)$ total reversal time.
- **Space Complexity:** $\mathcal{O}(W)$ where $W$ is the maximum width of the tree ($\le \lceil N/2 \rceil \implies \mathcal{O}(N)$ queue memory in the worst-case balanced tree).
- **Auxiliary Output Space:** $\mathcal{O}(N)$ to construct the returned nested 2D list.
