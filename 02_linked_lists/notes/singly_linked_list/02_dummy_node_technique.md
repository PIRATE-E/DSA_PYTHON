# 🔗 Singly Linked List — The Sentinel / Dummy Node Technique

> **Core Identity:** Creating a fake/virtual node `dummy = ListNode(0, head)` in front of the list to convert dangerous head boundary cases into ordinary middle-node operations.  
> **Master Anchor Problems:** LeetCode #203 (Remove Linked List Elements), LeetCode #19 (Remove Nth Node From End), LeetCode #21 (Merge Two Sorted Lists), LeetCode #86 (Partition List).

---

## 📺 Recommended Learning Video Sources
- 🎥 **[NeetCode LeetCode 203 — Remove Linked List Elements](https://youtu.be/JI71sXTcAbg)** — Visual demonstration of why the Dummy Node eliminates 100% of head deletion special cases.
- 🎥 **[NeetCode LeetCode 19 — Remove Nth Node From End of List](https://youtu.be/XVuQxVej6y8)** — Two-pointer offset with Dummy Node.

---

## 🌍 1. Physical Metaphor: The Tow-Truck Hitch

Imagine you are driving a train of cars:
- If you need to remove car #3, you simply unhook car #2 and hook it to car #4 (`curr.next = curr.next.next`).
- But what if you need to remove car #1 (the **Engine / Head**)?
  - Without a dummy: You must write special logic to replace the driver and engine!
  - With a dummy: You attach a **Tow-Truck (Dummy Node)** in front of car #1. Now car #1 is just an ordinary interior car! To delete car #1, the tow-truck simply hitches directly to car #2!

```text
Title: Dummy Node / Sentinel Head Geometry

Without Dummy (Deleting head=1 requires special `head = head.next`):
[ Head: 1 ] ───> [ 2 ] ───> [ 3 ] ───> None

With Dummy Node (Deleting 1 is identical to deleting any other node!):
[ Dummy: 0 ] ───> [ Head: 1 ] ───> [ 2 ] ───> [ 3 ] ───> None
      │                               ▲
      └───────────────────────────────┘  (dummy.next = dummy.next.next)
```

---

## ⚡ 2. The 3 Scenarios Where Dummy Node is Mandatory

1. **The Head Itself Might Be Deleted or Replaced:** (e.g., removing all nodes with `val == target` when the first 3 nodes all equal target).
2. **Building a New Linked List from Scratch:** (e.g., merging two sorted lists in LC #21).
3. **Partitioning or Reorganizing Lists into Two Halves:** (e.g., LC #86 Partition List).

---

## 🏗️ 3. Python Code Blueprint: Remove Elements (LeetCode #203)

```python
def removeElements(head: ListNode | None, val: int) -> ListNode | None:
    dummy = ListNode(0, head)
    curr = dummy
    
    while curr.next:
        if curr.next.val == val:
            # Delete by bypassing the target node
            curr.next = curr.next.next
        else:
            # Only advance when no deletion occurred!
            curr = curr.next
            
    return dummy.next  # Real head is always dummy.next!
```

---

## ⚠️ 4. Learner Pitfall Archive & Failure Log

```text
Title: Traps Encountered During Dummy Node Practice

1. Advancing curr Unconditionally on Deletion:
   - Mistake: Writing `curr = curr.next` immediately after `curr.next = curr.next.next`.
   - Why it fails: If two consecutive nodes have the target value (e.g. `1 -> 7 -> 7 -> 2`, deleting 7), advancing immediately skips checking the second 7!
   - Correct: Put `curr = curr.next` inside the `else:` branch.

2. Returning `head` Instead of `dummy.next`:
   - Mistake: `return head` at the end of the function.
   - Why it fails: If the original head was deleted, variable `head` still points to the old deleted node in memory!
   - Correct: ALWAYS return `dummy.next`.

3. Forgetting to Sever Trailing Target Links (Tail Stitching Approach):
   - Mistake: In an active writer/scanner pattern (`last_unique.next = curr; last_unique = curr`), failing to set `last_unique.next = None` when hitting a target node.
   - Why it fails: If the list ends with target values (e.g. `[1, 2, 6, 6]`, val=6), the old tail pointer will still point to the trailing `6`!
   - Correct: Set `last_unique.next = None` on target encounters to cleanly sever trailing links.
```
