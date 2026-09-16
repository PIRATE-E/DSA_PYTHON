# 🐢🐇 Fast & Slow Pointers — Reorder List (The 3-Step Symphony)

> **Core Identity:** Reordering a singly linked list from $L_0 \to L_1 \to \dots \to L_n$ into $L_0 \to L_n \to L_1 \to L_{n-1} \dots$ in $O(N)$ time and $O(1)$ auxiliary space.  
> **Master Anchor Problem:** LeetCode #143 (Reorder List).  
> **Prerequisites:** LeetCode #876 (Middle of the Linked List), LeetCode #206 (Reverse Linked List), LeetCode #21 (Merge Two Sorted Lists).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode — Reorder List](https://youtu.be/S5bfdUTrKLM)** — Step-by-step breakdown of midpoint splitting, list reversal, and pointer interleaving.

---

## 🌍 1. Physical Metaphor: The Riffle Card Shuffle

Imagine a deck of playing cards arranged in order:
1. **The Split:** You cut the deck into two equal halves (Left Stack and Right Stack).
2. **The Inversion:** You pick up the Right Stack and flip it completely upside down so the highest card is on top.
3. **The Riffle Stitch:** You merge the two stacks together by interleaving them: one card from the Left Stack, one card from the Right Stack, alternating until all cards are combined.

```text
Title: The 3-Step Reorder Symphony

Original: [ 1 ] ──► [ 2 ] ──► [ 3 ] ──► [ 4 ] ──► [ 5 ] ──► None

Step 1: Cut at Midpoint & Sever Connection
        First Half (p1):   [ 1 ] ──► [ 2 ] ──► [ 3 ] ──► None
        Second Half:       [ 4 ] ──► [ 5 ] ──► None

Step 2: Reverse Second Half In-Place
        Second Half (p2):  [ 5 ] ──► [ 4 ] ──► None

Step 3: Alternating Zipper Stitch
        [ 1 ] ──► [ 5 ] ──► [ 2 ] ──► [ 4 ] ──► [ 3 ] ──► None
```

---

## 🔑 2. Core Theory & The 3 Movements

LeetCode #143 is called the **Master Symphony** because it doesn't introduce any new algorithms; it synchronizes three techniques you have already mastered:

1. **Movement 1: Find Midpoint & Sever Link (Hare & Tortoise):**
   - Advance `slow` and `fast` until `fast.next and fast.next.next` reach `None`.
   - Anchor `second = slow.next`.
   - **MANDATORY:** Sever the bond: `slow.next = None`!
2. **Movement 2: Reverse Second Half In-Place (LC #206):**
   - Reverse the second half using `prev = None`, `curr = second`.
   - When finished, `prev` is the new head of the reversed second half.
3. **Movement 3: Zipper Interleave Stitch (LC #21 variation):**
   - Use two pointers: `p1 = head` and `p2 = prev`.
   - Save upcoming nodes: `nxt1 = p1.next`, `nxt2 = p2.next`.
   - Wire together: `p1.next = p2`, `p2.next = nxt1`.
   - Advance cursors: `p1 = nxt1`, `p2 = nxt2`.

---

## 👁️ 3. Visual Model: Atomic Wire Reconnection

```text
At the start of an interleave step:
p1 points to Node(1), nxt1 points to Node(2)
p2 points to Node(5), nxt2 points to Node(4)

Step A: Save Next Nodes (Preserve Heap References)
        nxt1 = p1.next   # holds Node(2)
        nxt2 = p2.next   # holds Node(4)

Step B: Cross-Wire Links
        p1.next = p2     # 1 points to 5!
        p2.next = nxt1   # 5 points to 2!

Result after 1 stitch:
        [ 1 ] ──► [ 5 ] ──► [ 2 ] ...

Step C: Advance Pointers
        p1 = nxt1        # p1 is now at Node(2)
        p2 = nxt2        # p2 is now at Node(4)
```

---

## ⚡ 4. Python Code Blueprint

```python
def reorderList(head: ListNode | None) -> None:
    if not head or not head.next or not head.next.next:
        return

    # 1. Find midpoint (slow stops at end of first half)
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2. Sever first half and reverse second half
    second = slow.next
    slow.next = None  # Mandatory severance!

    prev = None
    curr = second
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    # 3. Zipper Interleave Stitch
    p1 = head
    p2 = prev
    while p2:
        nxt1 = p1.next
        nxt2 = p2.next

        p1.next = p2
        p2.next = nxt1

        p1 = nxt1
        p2 = nxt2
```

---

## ⚠️ 5. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Reorder List Practice

1. Missing Severance (The Infinite Cycle Trap):
   - Mistake: Forgetting to write `slow.next = None` after capturing `second = slow.next`.
   - Why it fails: The tail of the first half still points into the second half. When the zipper stitch rewires pointers, it creates a circular loop that hangs indefinitely or crashes with infinite recursion.

2. Loop Termination Invariant (`while p2:` vs `while p1 and p2:`):
   - For an odd-length list (e.g. 5 nodes), the first half has 3 nodes (`1, 2, 3`) and the second half has 2 nodes (`5, 4`).
   - The second half (`p2`) will ALWAYS be equal to or shorter than the first half (`p1`).
   - Therefore, looping `while p2:` guarantees that when `p2` runs out of nodes, `p1` is already sitting at the final center node with its `.next = None` cleanly intact!

3. Premature Pointer Overwrite Without Buffering (`head.next.next = next_head_bak` before moving `slow`):
   - Trap: Wiring `head.next = slow` and immediately mutating `head.next.next = next_head_bak` before advancing `slow`. Because `head.next` is `slow`, this overwrites `slow.next` in memory, destroying the link to the rest of the reversed list and trapping `slow` in a circular loop!
   - Resolution: Always buffer next pointers (`nxt1 = p1.next, nxt2 = p2.next`) or advance `slow = slow.next` BEFORE mutating `head.next.next`.

4. The Insertion Pointer Leap Misstep (`head = head.next` vs `head = next_head_bak`):
   - Trap: Advancing `head = head.next` after inserting `slow`. Because `head.next` was just wired to the newly inserted node, `head` only steps 1 node forward to the inserted node! On the next iteration, it splices the next node immediately after the inserted node, clustering inserts together (`1 -> 5 -> 4 -> 2 -> 3`).
   - Resolution: Advance `head` to your saved bookmark `head = next_head_bak` (jumping over the newly inserted node to the original continuation of the first half).
```
