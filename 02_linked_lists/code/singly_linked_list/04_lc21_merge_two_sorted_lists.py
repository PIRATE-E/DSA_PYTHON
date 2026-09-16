"""
Problem: Merge Two Sorted Lists (LeetCode #21)
Difficulty: Easy
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists into one sorted list. The list should be made by splicing together
the nodes of the first two lists. Return the head of the merged linked list.

Constraints:
• The number of nodes in both lists is in the range [0, 50].
• -100 <= Node.val <= 100
• Both list1 and list2 are sorted in non-decreasing order.
• Time Complexity Target: O(M + N) where M, N are lengths of list1 and list2.
• Auxiliary Space Complexity Target: O(1) in-place pointer splicing (no new node allocations).

Benchmark Test Cases:
1. list1 = [1, 2, 4], list2 = [1, 3, 4] -> Output: [1, 1, 2, 3, 4, 4]
2. list1 = [], list2 = []               -> Output: []
3. list1 = [], list2 = [0]              -> Output: [0]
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
    """
    task merge 2 sorted linked list ..

    strategy :-->
            take one's right_next_ls_1 from curr_ls_1 (start from dummy means curr_ls_1 = dummy)
            take another's right_next_ls_2 from curr_ls_2

            if the right_next_ls_2 < right_next_ls_1
            curr_ls_1.next = right_next_ls_2
            right_next_ls_2.next = right_next_ls_1
            curr_ls_1 = curr_ls_1.next

    """

    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:

        dummy = ListNode(0, None)
        start = dummy

        while list1 and list2:
            if list1.val < list2.val:
                dummy.next = list1
                list1 = list1.next
            else:
                dummy.next = list2
                list2 = list2.next
            dummy = dummy.next

        if not list2:
            dummy.next = list1
        else:
            dummy.next = list2

        return start.next


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Standard overlapping lists
    t1_a = build_list([1, 2, 4])
    t1_b = build_list([1, 3, 4])
    r1 = solver.mergeTwoLists(t1_a, t1_b)
    print(
        f"Test 1 | Got: {to_list(r1)} | Expected: [1, 1, 2, 3, 4, 4] | {'PASS' if to_list(r1) == [1, 1, 2, 3, 4, 4] else 'FAIL'}"
    )
    #
    # # Test 2: Both empty
    # t2_a = build_list([])
    # t2_b = build_list([])
    # r2 = solver.mergeTwoLists(t2_a, t2_b)
    # print(
    #     f"Test 2 | Got: {to_list(r2)} | Expected: [] | {'PASS' if to_list(r2) == [] else 'FAIL'}"
    # )
    #
    # # Test 3: One list empty
    # t3_a = build_list([])
    # t3_b = build_list([0])
    # r3 = solver.mergeTwoLists(t3_a, t3_b)
    # print(
    #     f"Test 3 | Got: {to_list(r3)} | Expected: [0] | {'PASS' if to_list(r3) == [0] else 'FAIL'}"
    # )
