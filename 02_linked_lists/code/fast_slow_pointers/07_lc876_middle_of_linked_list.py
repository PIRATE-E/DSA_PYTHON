"""
Problem: Middle of the Linked List (LeetCode #876)
Difficulty: Easy
Subpackage: 02_linked_lists/code/fast_slow_pointers/

Problem Statement:
Given the head of a singly linked list, return the middle node of the linked list.
If there are two middle nodes, return the second middle node.

Constraints:
• The number of nodes in the list is in the range [1, 100].
• 1 <= Node.val <= 100
• Time Complexity Target: O(N) single pass.
• Auxiliary Space Complexity Target: O(1) constant space.

Benchmark Test Cases:
1. head = [1, 2, 3, 4, 5]    -> Output: [3, 4, 5] (Middle is 3)
2. head = [1, 2, 3, 4, 5, 6] -> Output: [4, 5, 6] (Second middle is 4)
3. head = [1]                -> Output: [1] (Single node)
4. head = [1, 2]             -> Output: [2] (Second middle is 2)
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
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Return the middle node (or second middle if even) in a single pass.
        Archetype 3B: Variable-Speed Gap (Hare & Tortoise / 2x vs 1x).

        Args:
            head: Head of the singly linked list.
        Returns:
            The middle ListNode object.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        dummy = ListNode(0, head)
        print(dummy)
        slow = dummy
        fast = head
        start_inx = 0  ## fast at head
        last_remainder = None  ## for maintaining that the slow must be even
        while fast:
            fast = fast.next
            if (last_remainder := start_inx % 2) == 0:
                slow = slow.next
            start_inx += 1
        print(
            f"****fast exausted =={fast.val if fast else None} ****slow=={slow.val}",
            f"****last_remainder=={last_remainder} ****start_inx=={start_inx}",
        )
        if last_remainder and last_remainder != 0:
            slow = slow.next

        return slow


"""
        ** if the conditions are not to use any counter any indexing **

    # The Canonical 4-Line Implementation:
    def middleNode(head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow


"""


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Odd length list [1, 2, 3, 4, 5] -> middle is 3
    t1 = build_list([1, 2, 3, 4, 5])
    r1 = solver.middleNode(t1)
    print(
        f"Test 1 | Got: {to_list(r1)} | Expected: [3, 4, 5] | {'PASS' if to_list(r1) == [3, 4, 5] else 'FAIL'}"
    )

    # Test 2: Even length list [1, 2, 3, 4, 5, 6] -> second middle is 4
    t2 = build_list([1, 2, 3, 4, 5, 6])
    r2 = solver.middleNode(t2)
    print(
        f"Test 2 | Got: {to_list(r2)} | Expected: [4, 5, 6] | {'PASS' if to_list(r2) == [4, 5, 6] else 'FAIL'}"
    )

    # Test 3: Single node [1] -> middle is 1
    t3 = build_list([1])
    r3 = solver.middleNode(t3)
    print(
        f"Test 3 | Got: {to_list(r3)} | Expected: [1] | {'PASS' if to_list(r3) == [1] else 'FAIL'}"
    )

    # Test 4: Two nodes [1, 2] -> second middle is 2
    t4 = build_list([1, 2])
    r4 = solver.middleNode(t4)
    print(
        f"Test 4 | Got: {to_list(r4)} | Expected: [2] | {'PASS' if to_list(r4) == [2] else 'FAIL'}"
    )
