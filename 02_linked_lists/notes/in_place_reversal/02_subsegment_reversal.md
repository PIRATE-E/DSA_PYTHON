# 🔄 In-Place Reversal — Subsegment Reversal (The Head-Insertion Leapfrog)

> **Core Identity:** Reversing a contiguous subsegment between 1-based indices `left` and `right` in a single pass ($O(N)$ time, $O(1)$ auxiliary space) without disconnecting outer boundaries.  
> **Master Anchor Problem:** [`06_lc92_reverse_linked_list_ii.py`](../../code/singly_linked_list/06_lc92_reverse_linked_list_ii.py) (LeetCode #92 — Reverse Linked List II).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — LeetCode 92 Reverse Linked List II](https://youtu.be/RF_M9tX4Eag)** — Visual step-by-step breakdown comparing 3-pointer brigade vs in-place head-insertion.
- 🎥 **[Striver — Reverse a Linked List from position m to n](https://youtu.be/t_BCyp7Gssw)** — Deep dive into boundary tracking and pointer reconnection.

---

## 🌍 1. Physical Metaphor: The Pez Dispenser / Bookshelf Slot

Why don't we move `curr` down the line like in LC #206?
- In **LC #206 (Pointer Brigade)**, you are a hiker walking down a road from start to finish. You visit each node, turn its sign backward, and walk forward (`prev = curr; curr = nxt`).
- In **LC #92 (Subsegment Reversal)**, you are standing at a **Pez Candy Dispenser**:
  - `pre` is the base plate.
  - `start` is the candy dispenser spring.
  - Every time you push down, `start` doesn't move — but the next candy (`then = start.next`) pops out!
  - You take that candy (`then`) and snap it right on top of the base plate (`pre.next = then`).
  - `start`'s hook automatically latches to the next candy down in the tube (`start.next = then.next`).
  - You do this exactly `right - left` times. `start` never had to walk down the street — the street was pulled to `start`!

---

## ⚡ 2. The Great Reversal Showdown: Pointer Brigade vs Head-Insertion

| Feature | Technique 1: Pointer Brigade (LC #206) | Technique 2: Head-Insertion Leapfrog (LC #92) |
| :--- | :--- | :--- |
| **Pointers Used** | 3 moving pointers: `prev`, `curr`, `nxt` | 3 pointers: `pre` (fixed), `start` (fixed), `then` (dynamic) |
| **Pointer Motion** | All pointers **slide forward** on every step | `pre` and `start` **NEVER move**! |
| **How It Advances** | Explicitly reassigning `curr = nxt` | `start.next` automatically updates to the next unreversed node! |
| **Outer Links** | Severed into 3 pieces; requires re-stitching ends | Outer links (`pre` and tail) stay intact on **every single step** |
| **Loop Control** | `while curr:` (runs until end of list) | `for _ in range(right - left):` (strictly bounded) |
| **When to Use** | Reversing the **entire list** head-to-tail | Reversing a **subsegment** `[left..right]` in a single pass |

---

## 🔍 3. Why Doesn't It Loop Infinitely If `start` Doesn't Move?

The core question that confuses developers:
*"If `start` stays on Node 2 forever, how does the algorithm reach Node 4 without going infinite?"*

Look at what happens to `start.next` in memory on each step of `[1, 2, 3, 4, 5]` with `left=2, right=4`:

```text
Title: The Conveyor Feeder Effect of 'start.next'

Round 0: start is Node 2.
         Who is start.next? Node 3!
         Action: Pluck Node 3. Rewire: start.next = then.next (Node 2 -> Node 4).

Round 1: start is STILL Node 2.
         Who is start.next NOW? Node 4!
         (The unreversed list moved TO start! start didn't have to move!)
         Action: Pluck Node 4. Rewire: start.next = then.next (Node 2 -> Node 5).

Round 2: Loop terminates! (Ran right - left = 2 times).
         Final state: [1 -> 4 -> 3 -> 2 -> 5].
```

**The Resolution:** Even though the pointer variable `start` is still holding onto `Node 2`, **`Node 2`'s `.next` attribute changes on every single iteration**. It acts like a conveyor belt feeding the remaining unreversed nodes directly into your hand!

---

## 💻 4. The Canonical 4-Line Loop Template

```python
def reverseBetween(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    # 1. Sentinel dummy node guards against left = 1 (head reversal)
    dummy = ListNode(0, head)
    pre = dummy
    
    # 2. Walk pre to index (left - 1)
    for _ in range(left - 1):
        pre = pre.next
        
    # 3. start is the first node of the subsegment
    start = pre.next
    
    # 4. Leapfrog exactly (right - left) times
    for _ in range(right - left):
        then = start.next        # Grab the node to leap
        start.next = then.next   # Bridge start to the node after then
        then.next = pre.next     # Point then back to the current subsegment head
        pre.next = then          # Latch pre to then (then is the new subsegment head)
        
    return dummy.next
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps in Subsegment Reversal (LeetCode #92)

1. The "Why Isn't Curr Moving?" Panic:
   - Trap: Trying to advance `start = start.next` inside the loop.
   - Why it fails: Advancing `start` destroys the anchor! `start` must remain glued to the original first node (which becomes the tail of the reversed section).
   - Rule: `pre` and `start` NEVER move inside the reversal loop.

2. The then.next Destination Trap (then.next = start vs then.next = pre.next):
   - Trap: Writing `then.next = start` instead of `then.next = pre.next`.
   - Why it fails: In Round 1, `pre.next` happens to be `start` (Node 2), so `then.next = start` seems to work. But in Round 2, the current front is Node 3! Pointing Node 4 to `start` (Node 2) skips Node 3 and creates a cycle or severed list!
   - Invariant: ALWAYS point to `pre.next` (`then.next = pre.next`), which is the dynamic front of the reversed section!

3. Head Reversal Crash (left = 1):
   - Trap: Starting `pre = head` crashes when `left = 1` because there is no node before index 1.
   - Fix: Always initialize `pre = dummy`, where `dummy = ListNode(0, head)`. Taking `left - 1` steps from `dummy` lands on `dummy` itself when `left = 1`.

4. The Head Demotion Return Trap (`return head` vs `return dummy.next`):
   - Trap: Writing `return head` at the end of `reverseBetween`.
   - Why it fails on `left = 1`: When `left = 1`, the original head is demoted to the tail of the reversed section. The variable `head` is still glued to that demoted node (e.g. Node 1 in [1, 2, 3] reversed to [2, 1, 3]). Returning `head` returns [1 -> 3], completely skipping the new front [2]!
   - Invariant: ALWAYS return `dummy.next`. The sentinel dummy node is the ONLY pointer guaranteed to hold the true locomotive of the train regardless of whether the head moved.
```
