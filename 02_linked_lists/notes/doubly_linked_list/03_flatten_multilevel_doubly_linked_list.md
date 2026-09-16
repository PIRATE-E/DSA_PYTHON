# 🌲 Doubly Linked List — Flatten a Multilevel Doubly Linked List (LeetCode #430)

> **Core Identity:** Hierarchical pointer manipulation bridging Doubly Linked Lists and Depth-First Search (DFS). Flattening splices nested vertical child branches directly into the horizontal doubly-linked chain in-place in $O(N)$ time and $O(1)$ space.  
> **Master Anchor Problem:** LeetCode #430 (Flatten a Multilevel Doubly Linked List).  
> **Prerequisites:** Doubly Linked List Node Anatomy (`val`, `prev`, `next`), In-Place Pointer Rewiring.

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Flatten a Multilevel Doubly Linked List](https://youtu.be/rb4a0p92gQo)** — Clean visual explanation of iterative pointer splicing vs recursive DFS traversal.
- 🎥 **[Kevin Naughton Jr. — Flatten a Multilevel Doubly Linked List](https://youtu.be/39dO6rffk7k)** — Step-by-step pointer reassignment walkthrough.

---

## 🌍 1. Physical Metaphor: The Highway Scenic Detour

Imagine you are embarking on a cross-country road trip on **Main Highway 1**:

```text
Main Highway:      [ Exit 1 ] <═════> [ Exit 2 ] <════════════════════════> [ Exit 3 ] <═════> [ Exit 4 ]
                                         │
                                         ▼ (Detour Ramp: child pointer)
Scenic Detour:                        [ View 7 ] <═════> [ View 8 ] <═════> [ View 9 ]
```

1. **The Detour Rule:**
   - You are driving east along the highway from **Exit 1** to **Exit 2**.
   - At **Exit 2**, you see a marked exit ramp pointing downwards to a **Scenic Detour (`child` pointer)**.
   - The road trip rule mandates: **If a detour ramp exists, you must take it immediately.**
2. **Driving the Detour:**
   - You drive down the ramp into **View 7**, proceed along the detour to **View 8**, and reach the end of the detour at **View 9**.
3. **Re-merging with the Main Highway:**
   - Once the detour ends at **View 9**, the road merges directly back onto **Main Highway 1**, picking up right after Exit 2 at **Exit 3**!
4. **Dismantling the Ramp:**
   - After merging, the detour ramp from Exit 2 is permanently closed (`curr.child = None`).
   - The result is now one single continuous, flat highway:
     `[ 1 ] <═══> [ 2 ] <═══> [ 7 ] <═══> [ 8 ] <═══> [ 9 ] <═══> [ 3 ] <═══> [ 4 ]`

---

## 🔑 2. Demystifying the `child` Pointer & DFS

### What is a `child` pointer physically in memory?
In a standard Doubly Linked List, every node has **2 directional pointers**:
- `prev` (backward wire): points to the previous neighbor.
- `next` (forward wire): points to the next neighbor.

A **Multilevel Node** adds a **3rd directional wire**:
- `child` (downward wire): points to the head of an entirely separate, nested doubly linked list!

```text
Title: Node Anatomy with 3 Pointers
           ┌──────────────┐
           │     prev     │ ◄─── backward wire
           ├──────────────┤
           │     val      │
           ├──────────────┤
           │     next     │ ───► forward wire
           ├──────────────┤
           │    child     │ ───► downward wire (new mini-list)
           └──────────────┘
```

### Why is this called "Depth-First Search" (DFS)?
- **Depth-First (explore deep before wide):** Whenever you stand at a node with both a forward wire (`next`) and a downward wire (`child`), you **always prioritize exploring the downward wire to its very bottom** before resuming your horizontal journey.
- **Why it looks like a Binary Tree:**
  - If you tilt your head 45 degrees:
    - `child` pointer acts like the `left` subtree.
    - `next` pointer acts like the `right` subtree.
  - Flattening the list produces the exact same node ordering as a **Preorder DFS Tree Traversal** (`Node -> Child Subtree -> Next Subtree`).

---

## ⚡ 3. The 4-Wire Splicing Protocol ($O(1)$ Space)

When our cursor `curr` encounters a node where `curr.child is not None`:

```text
Title: Initial Multi-Level State Before Splicing
Level 1:   ... <═════> [ curr ] <════════════════════════════════════> [ nxt_bak ] <═════> ...
                          │
                          ▼ (child)
Level 2:               [ child_head ] <═════> ... <═════> [ child_tail ]
```

We execute 4 atomic pointer rewirings:

```python
# Step 1: Save the next horizontal neighbor
nxt_bak = curr.next

# Step 2: Walk to the end of the child branch to find its tail
child_tail = curr.child
while child_tail.next:
    child_tail = child_tail.next

# Step 3: Connect child_tail to nxt_bak (if nxt_bak exists)
child_tail.next = nxt_bak
if nxt_bak:
    nxt_bak.prev = child_tail

# Step 4: Splice curr to child_head and erase child pointer
curr.next = curr.child
curr.child.prev = curr
curr.child = None  # CRITICAL INVARIANT: The downward switch is dismantled!
```

```text
Title: Final Flat Doubly Linked State After Splicing
... <═════> [ curr ] <═════> [ child_head ] <═════> ... <═════> [ child_tail ] <═════> [ nxt_bak ] <═════> ...
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered in Multilevel Linked List Flattening

1. The Orphaned Child Pointer Trap:
   - Mistake: Splicing curr.next to curr.child and child_tail.next to nxt_bak, but forgetting curr.child = None.
   - Why it fails: LeetCode's judge specifically validates that ALL child pointers are None. If any child pointer remains, the solution is immediately rejected with "Output has child pointers!".
   - Rule: Whenever curr.child is spliced into curr.next, ALWAYS immediately execute curr.child = None.

2. The Terminal Tail NoneType Crash:
   - Mistake: Blindly executing nxt_bak.prev = child_tail without checking if nxt_bak is None.
   - Why it fails: If curr was the very last node on the main line (e.g. Exit 4), curr.next is None. Attempting None.prev raises AttributeError: 'NoneType' object has no attribute 'prev'.
   - Rule: Always guard with `if nxt_bak: nxt_bak.prev = child_tail`.

3. The Backward Link Blindspot (Broken Prev):
   - Mistake: Wiring curr.next = curr.child and child_tail.next = nxt_bak, but forgetting curr.child.prev = curr.
   - Why it fails: A doubly linked list requires bidirectional integrity. If child_head.prev remains None, traversing backward from the tail crashes or stops prematurely.
   - Rule: Every forward connection (A.next = B) MUST be paired with its backward connection (B.prev = A).

4. Jumping over Nested Children:
   - Mistake: Advancing curr = nxt_bak after splicing.
   - Why it fails: If child_head itself had a child, jumping straight to nxt_bak skips child_head's child!
   - Rule: Only advance curr = curr.next one step at a time so that newly spliced child branches are naturally visited and flattened in subsequent iterations.
```

---

## 🧠 5. Master Cheat Sheet: The 3 Strategies for Nested Hierarchies

When transitioning from 1D linear structures to multi-level hierarchies (trees, nested lists, graphs), computer science relies on 3 universal strategies:

### Strategy 1: The Accordion Unfold (Iterative 1-Step March) — $O(1)$ Space
- **Mental Model:** A folding accordion or telescoping antenna. Splicing a child branch pulls it directly onto the conveyor belt right in front of `curr`.
- **How it handles arbitrary nesting:** 
  - `curr` simply steps forward: `curr = curr.next`.
  - Because the child list was inserted immediately ahead, `curr`'s very next step lands on `child_head`.
  - If `child_head` has its own child, the exact same splicing occurs again, unfolding level 3 right in front of `curr`!
  - You never jump ahead to `nxt_bak`. You march node-by-node. Every nested child unfolds into your path automatically.
- **Complexity:** $O(N)$ time, $O(1)$ auxiliary space.

### Strategy 2: The Backpack / LIFO Stack (Explicit Memory) — $O(D)$ Space
- **Mental Model:** Dropping unvisited highway branches into a backpack (Last-In, First-Out).
- **How it handles arbitrary nesting:**
  - Stand at `curr`. If `curr.next` exists, push `curr.next` into the backpack.
  - If `curr.child` exists, push `curr.child` into the backpack.
  - Pop the top item from the backpack and make it the next node of your flattened chain.
  - Because `curr.child` was pushed last, it pops first! This guarantees depth-first ordering across infinite levels.
- **Complexity:** $O(N)$ time, $O(D)$ auxiliary space where $D$ is max nesting depth.

### Strategy 3: The Russian Doll / Divide-and-Conquer (Recursion) — $O(D)$ Space
- **Mental Model:** Delegating to a sub-worker with a strict contract: `flatten_dfs(head) -> tail`.
- **How it handles arbitrary nesting:**
  - Base case: if node has no child, return node.
  - Recursive step: call `child_tail = flatten_dfs(curr.child)`.
  - Connect `child_tail` to `curr.next`, and `curr.next` to `curr.child`.
  - Recurse on the original `curr.next`.
- **Complexity:** $O(N)$ time, $O(D)$ call stack space.

| Strategy | Auxiliary Space | Mechanism | Best Used When |
| :--- | :--- | :--- | :--- |
| **1. Accordion Unfold** | **$O(1)$ Strictly In-Place** | 1-step `curr = curr.next` | Pointers can be spliced immediately without order loss |
| **2. Backpack Stack** | **$O(D)$ Memory** | Explicit `stack = [head]` | Generalizing to Trees & Graphs where nodes lack backlinks |
| **3. Russian Doll DFS** | **$O(D)$ Call Stack** | Return sub-tail contract | Recursive problem decomposition (Binary Trees) |

