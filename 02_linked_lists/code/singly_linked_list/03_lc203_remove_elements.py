"""
Problem: Remove Linked List Elements (LeetCode #203)
Difficulty: Easy
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
Given the head of a linked list and an integer val, remove all the nodes of the linked list
that have Node.val == val, and return the new head.

Constraints:
• The number of nodes in the list is in the range [0, 10^4].
• 1 <= Node.val <= 50
• 0 <= val <= 50
• Time Complexity Target: O(N) single pass.
• Space Complexity Target: O(1) in-place pointer bypass (no extra array allocation).

Benchmark Test Cases:
1. head = [1, 2, 6, 3, 4, 5, 6], val = 6 -> Output: [1, 2, 3, 4, 5]
2. head = [], val = 1                   -> Output: []
3. head = [7, 7, 7, 7], val = 7          -> Output: []
"""

from typing import Optional


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
class ListNode:
    def __init__(self, val: int = 0, next: Optional['ListNode'] = None):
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
        return " -> ".join(nodes) + ("" if nodes and "Cycle" in nodes[-1] else " -> None")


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
# 🎯 SECTION 3: YOUR WORKSPACE (OFFICIALLY ACCEPTED SOLUTION)
# ==============================================================================
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        """
        Removes all nodes with value equal to `val` using Sentinel Dummy Head & In-Place Tail Stitching.
        Time: O(N) single pass.
        Space: O(1) in-place.
        """
        dummy = ListNode(0, head)
        last_unique = dummy
        curr = dummy.next

        while curr:
            if curr.val != val:
                last_unique.next = curr
                last_unique = curr
            else:
                # Sever trailing link in case the list ends with target values
                last_unique.next = None
            curr = curr.next

        return dummy.next


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Mixed interior and tail matches
    t1 = build_list([1, 2, 6, 3, 6, 4, 6, 5, 6])
    r1 = solver.removeElements(t1, 6)
    print(f"Test 1 | Got: {to_list(r1)} | Expected: [1, 2, 3, 4, 5] | {'PASS' if to_list(r1) == [1, 2, 3, 4, 5] else 'FAIL'}")

    # Test 2: Empty list
    t2 = build_list([])
    r2 = solver.removeElements(t2, 1)
    print(f"Test 2 | Got: {to_list(r2)} | Expected: [] | {'PASS' if to_list(r2) == [] else 'FAIL'}")

    # Test 3: All nodes match target (Entire list removed)
    t3 = build_list([7, 7, 7, 7])
    r3 = solver.removeElements(t3, 7)
    print(f"Test 3 | Got: {to_list(r3)} | Expected: [] | {'PASS' if to_list(r3) == [] else 'FAIL'}")
