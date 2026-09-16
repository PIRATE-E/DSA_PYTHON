"""
Problem: Reverse Linked List (LeetCode #206)
Difficulty: Easy
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
Given the head of a singly linked list, reverse the list, and return the reversed list's new head.

Constraints:
• The number of nodes in the list is the range [0, 5000].
• -5000 <= Node.val <= 5000
• Time Complexity Target: O(N) single pass.
• Space Complexity Target: O(1) in-place pointer reversal (no new nodes or arrays allocated).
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
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        In-place 3-pointer reversal dance:

        Input:
            head: The head node of the already-existing linked list.
        Returns:
            The new head node of the reversed list.
        """
        # 👇 YOUR CODE GOES HERE 👇
        prev = None
        curr = head

        while curr:
            nxt = curr.next  # 1. Save future node before severing connection
            curr.next = prev  # 2. Reverse arrow to point to previous node
            prev = curr  # 3. Move prev forward
            curr = nxt  # 4. Move curr forward

        return prev  # 'prev' is now the new head!


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Standard 5-node list
    t1 = build_list([1, 2, 3, 4, 5])
    r1 = solver.reverseList(t1)
    print(
        f"Test 1 | Got: {to_list(r1)} | Expected: [5, 4, 3, 2, 1] | {'PASS' if to_list(r1) == [5, 4, 3, 2, 1] else 'FAIL'}"
    )

    # Test 2: 2-node list
    t2 = build_list([1, 2])
    r2 = solver.reverseList(t2)
    print(
        f"Test 2 | Got: {to_list(r2)} | Expected: [2, 1] | {'PASS' if to_list(r2) == [2, 1] else 'FAIL'}"
    )

    # Test 3: Empty list
    t3 = build_list([])
    r3 = solver.reverseList(t3)
    print(
        f"Test 3 | Got: {to_list(r3)} | Expected: [] | {'PASS' if to_list(r3) == [] else 'FAIL'}"
    )
