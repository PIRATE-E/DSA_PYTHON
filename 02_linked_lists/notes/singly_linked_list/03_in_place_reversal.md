# 🔗 Singly Linked List — In-Place Pointer Reversal

> **Core Identity:** Reversing the direction of pointer arrows in $O(N)$ time and $O(1)$ auxiliary space without allocating new nodes.  
> **Master Anchor Problems:** LeetCode #206 (Reverse Linked List), LeetCode #92 (Reverse Linked List II — Subsegment), LeetCode #25 (Reverse Nodes in k-Group).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 206 — Reverse Linked List (Iterative & Recursive)](https://youtu.be/G0_I-ZF0S38)** — Visual 3-pointer step-by-step dance.
- 🎥 **[NeetCode LeetCode 92 — Reverse Linked List II](https://youtu.be/RF_M9tX4Eag)** — Subsegment in-place pointer stitching.

---

## 🌍 1. Physical Metaphor: The 3-Person Bucket Brigade

Imagine a line of people passing buckets:
- **`prev` (Person behind you):** Starts as `None` (empty ground).
- **`curr` (You):** Holding the current node.
- **`nxt` (Person ahead of you):** Your scout holding the rest of the line so it doesn't get lost!

### The 4-Step Reversal Dance on Every Tick:
1. **Save Future Scout:** `nxt = curr.next` (Hold the rest of the line).
2. **Reverse Arrow:** `curr.next = prev` (Point backward to previous person).
3. **Step `prev` Forward:** `prev = curr` (The previous person steps up).
4. **Step `curr` Forward:** `curr = nxt` (You step forward to the scout).

```text
Title: Step-by-Step 3-Pointer In-Place Reversal Trace

Initial State:
  prev = None
  curr = [1] ───> [2] ───> [3] ───> None

Step 1:
  nxt = curr.next ([2])
  curr.next = prev (None)
  prev = curr ([1])
  curr = nxt ([2])
  State: None <─── [1] (prev)     [2] (curr) ───> [3] (nxt)

Step 2:
  nxt = curr.next ([3])
  curr.next = prev ([1])
  prev = curr ([2])
  curr = nxt ([3])
  State: None <─── [1] <─── [2] (prev)     [3] (curr) ───> None

Step 3:
  nxt = curr.next (None)
  curr.next = prev ([2])
  prev = curr ([3])
  curr = nxt (None)
  State: None <─── [1] <─── [2] <─── [3] (prev)     curr = None

Final: `curr` is None, `prev` is the NEW HEAD [3]! Return `prev`.
```

---

## ⚡ 2. Python Code Blueprint: Reverse Linked List (LeetCode #206)

```python
def reverseList(head: ListNode | None) -> ListNode | None:
    prev = None
    curr = head
    
    while curr:
        nxt = curr.next     # 1. Save next node
        curr.next = prev    # 2. Reverse pointer
        prev = curr         # 3. Advance prev
        curr = nxt          # 4. Advance curr
        
    return prev  # prev is now the new head of the reversed list!
```

---

## ⚠️ 3. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During In-Place Reversal Practice

1. The Severed Downstream Reference Bug:
   - Mistake: Writing `curr.next = prev` BEFORE `nxt = curr.next`.
   - Why it fails: You overwrite the only link to the rest of the list! Nodes `[2] -> [3] -> ...` are lost forever.
   - Rule: ALWAYS secure `nxt = curr.next` on line 1 of the loop.

2. Returning `curr` Instead of `prev`:
   - Mistake: `return curr` at the end.
   - Why it fails: The while loop terminates ONLY when `curr is None`. Returning `curr` returns `None`!
   - Correct: `return prev` (which stopped on the final non-null node).
```
