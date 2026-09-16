"""
Problem: Remove Nth Node From End of List (LeetCode #19)
Difficulty: Medium
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
Given the head of a linked list, remove the nth node from the end of the list
and return its head.

Constraints:
• The number of nodes in the list is sz.
• 1 <= sz <= 30
• 0 <= Node.val <= 100
• 1 <= n <= sz
• Follow-up: Could you do this in one pass?
• Time Complexity Target: O(N) single pass.
• Auxiliary Space Complexity Target: O(1) in-place pointer manipulation.

Benchmark Test Cases:
1. head = [1, 2, 3, 4, 5], n = 2 -> Output: [1, 2, 3, 5]
2. head = [1], n = 1             -> Output: []
3. head = [1, 2], n = 1          -> Output: [1]
4. head = [1, 2], n = 2          -> Output: [2]  (Removes head!)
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
    """Helper: Builds a linked list from a Python list for local testing."""
    if not values:
        return None
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> list[int]:
    """Helper: Converts a linked list back to a Python list for local assertions."""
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
    def get_upcomming_node(self, n: int, head: ListNode | None):
        """
        returns the next n from the linked list
        if not returns null !!
        """
        inx = 0
        last: ListNode | None = None
        last = head
        while inx != n and last:
            last = last.next
            inx += 1
        return last

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        strategy !!
        bak woul be act as the back up because we would re wire the slow to its next !! to make slow vanished away
        up on when the fast is None !!


        Remove the nth node from the end in a single pass.
        Combines Sentinel Dummy Node with Fixed-Distance Two Pointers (Gap of n).

        Args:
            head: Head of the singly linked list.
            n: Position from the end (1-indexed) of the node to remove.
        Returns:
            The head of the modified linked list.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        dummy = ListNode(0, head)
        print(dummy, f"-- n={n}")
        ##
        slow = head
        bak = dummy
        fast = self.get_upcomming_node(n, slow)

        print(
            f"**** stage initializing pointers val = dummy={dummy.val}**slow={slow.val if slow else None}**fast={fast.val if fast else None}"
        )

        while fast:
            bak = slow
            slow = slow.next
            fast = fast.next
        bak.next = slow.next

        return dummy.next


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Standard case - remove 2nd from end (node 4)
    t1 = build_list([1, 2, 3, 4, 5])
    r1 = solver.removeNthFromEnd(t1, 2)
    print(
        f"Test 1 | Got: {to_list(r1)} | Expected: [1, 2, 3, 5] | {'PASS' if to_list(r1) == [1, 2, 3, 5] else 'FAIL'}"
    )

    # Test 2: Single node - remove 1st from end (becomes empty)
    t2 = build_list([1])
    r2 = solver.removeNthFromEnd(t2, 1)
    print(
        f"Test 2 | Got: {to_list(r2)} | Expected: [] | {'PASS' if to_list(r2) == [] else 'FAIL'}"
    )

    # Test 3: Two nodes - remove last (n = 1)
    t3 = build_list([1, 2])
    r3 = solver.removeNthFromEnd(t3, 1)
    print(
        f"Test 3 | Got: {to_list(r3)} | Expected: [1] | {'PASS' if to_list(r3) == [1] else 'FAIL'}"
    )

    # Test 4: Two nodes - remove head (n = 2)
    t4 = build_list([1, 2])
    r4 = solver.removeNthFromEnd(t4, 2)
    print(
        f"Test 4 | Got: {to_list(r4)} | Expected: [2] | {'PASS' if to_list(r4) == [2] else 'FAIL'}"
    )
