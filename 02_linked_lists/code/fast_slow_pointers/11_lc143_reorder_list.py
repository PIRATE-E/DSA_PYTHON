"""
Problem: Reorder List (LeetCode #143)
Difficulty: Medium
Subpackage: 02_linked_lists/code/fast_slow_pointers/

Problem Statement:
You are given the head of a singly linked-list:
L0 -> L1 -> ... -> Ln - 1 -> Ln

Reorder the list to be on the following form:
L0 -> Ln -> L1 -> Ln - 1 -> L2 -> Ln - 2 -> ...

You may not modify the values in the list's nodes. Only nodes themselves may be changed.
The reordering must be done in-place without returning a new list (return None).

Constraints:
• The number of nodes in the list is in the range [1, 5 * 10^4].
• 1 <= Node.val <= 1000
• Time Complexity Target: O(N) single pass.
• Auxiliary Space Target: O(1) in-place (no array conversions or extra nodes).

Benchmark Test Cases:
1. head = [1, 2, 3, 4]       -> Output: [1, 4, 2, 3]
2. head = [1, 2, 3, 4, 5]    -> Output: [1, 5, 2, 4, 3]
3. head = [1, 2]             -> Output: [1, 2]
4. head = [1]                -> Output: [1]
5. head = []                 -> Output: []
"""

from typing import Optional


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        nodes = []
        curr = self
        visited = set()
        while curr:
            if id(curr) in visited:
                nodes.append(f"Cycle({curr.val})")
                break
            visited.add(id(curr))
            nodes.append(str(curr.val))
            curr = curr.next
        return " -> ".join(nodes) + (
            "" if nodes and "Cycle" in nodes[-1] else " -> None"
        )


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS HELPERS (DO NOT MODIFY / OFFLINE RUNNER ONLY)
# ==============================================================================
def build_list(values: list[int]) -> Optional[ListNode]:
    """Helper: Converts a Python list into a Singly Linked List."""
    if not values:
        return None
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> list[int]:
    """Helper: Converts a Singly Linked List back to a Python list."""
    res = []
    curr = head
    while curr:
        res.append(curr.val)
        curr = curr.next
    return res


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Reorder list in-place into L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 ...
        The Grand Symphony: Hare & Tortoise Midpoint + In-Place Reversal + Zipper Weave.

        Movement 1 (Midpoint & Severance):
        - Stop slow at end of first half: while fast.next and fast.next.next:
        - Capture second = slow.next
        - MANDATORY SEVERANCE: slow.next = None (prevents infinite cycles!)

        Movement 2 (In-Place Reversal of Second Half):
        - Reverse second half using prev = None, curr = second
        - Resulting head is `prev`

        Movement 3 (Zipper Interleave Stitch):
        - p1 = head, p2 = prev
        - while p2:
            nxt1 = p1.next
            nxt2 = p2.next
            p1.next = p2
            p2.next = nxt1
            p1 = nxt1
            p2 = nxt2

        Do not return anything, modify head in-place instead.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇\
        print(head)

        start_inx = 0
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            start_inx += 1

        ##
        print(
            f"**fast=={fast.val if fast else None}**slow=={slow.val if slow else None}**mid_point=={start_inx}"
        )

        mid_point = slow
        prev = (
            None  ## upcomming head of the new linked which gonna weaved into the og !!
        )
        while mid_point:
            next_node = mid_point.next
            mid_point.next = prev
            prev = mid_point
            mid_point = next_node

        slow = prev
        print(f"reversed !! {slow}")

        while (
            start_inx != 0 and slow.next
        ):  ## because the only linked list which pionting the None
            ## because the og linked list never get broken to have 2 linked list there is 2 sub segment which we calling
            ## 2 different linked list so the now the weaving of between head and slow (mid_point)!!
            next_head_bak = head.next  ## save the next of the head !!
            head.next = slow  ## make the head points to the first of slow which is n-1 but now 1st because of reversed
            slow = slow.next  ## make the slow move forward for same !! operation !!
            head.next.next = next_head_bak  ## now points the that inserted node to the original node was there
            head = next_head_bak
            start_inx -= 1
        return head


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Even list [1, 2, 3, 4] -> [1, 4, 2, 3]
    t1 = build_list([1, 2, 3, 4])
    solver.reorderList(t1)
    r1 = to_list(t1)
    print(
        f"Test 1 | Got: {r1} | Expected: [1, 4, 2, 3] | {'PASS' if r1 == [1, 4, 2, 3] else 'FAIL'}"
    )

    # Test 2: Odd list [1, 2, 3, 4, 5] -> [1, 5, 2, 4, 3]
    t2 = build_list([1, 2, 3, 4, 5])
    solver.reorderList(t2)
    r2 = to_list(t2)
    print(
        f"Test 2 | Got: {r2} | Expected: [1, 5, 2, 4, 3] | {'PASS' if r2 == [1, 5, 2, 4, 3] else 'FAIL'}"
    )

    # Test 3: Two nodes [1, 2] -> [1, 2]
    t3 = build_list([1, 2])
    solver.reorderList(t3)
    r3 = to_list(t3)
    print(
        f"Test 3 | Got: {r3} | Expected: [1, 2] | {'PASS' if r3 == [1, 2] else 'FAIL'}"
    )

    # Test 4: Single node [1] -> [1]
    t4 = build_list([1])
    solver.reorderList(t4)
    r4 = to_list(t4)
    print(f"Test 4 | Got: {r4} | Expected: [1] | {'PASS' if r4 == [1] else 'FAIL'}")

    # Test 5: Empty list [] -> []
    t5 = build_list([])
    solver.reorderList(t5)
    r5 = to_list(t5)
    print(f"Test 5 | Got: {r5} | Expected: [] | {'PASS' if r5 == [] else 'FAIL'}")
