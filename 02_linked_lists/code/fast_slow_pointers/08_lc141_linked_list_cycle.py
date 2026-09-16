"""
Problem: Linked List Cycle (LeetCode #141)
Difficulty: Easy
Subpackage: 02_linked_lists/code/fast_slow_pointers/

Problem Statement:
Given head, the head of a linked list, determine if the linked list has a cycle in it.
There is a cycle in a linked list if there is some node in the list that can be reached again
by continuously following the next pointer.
Return true if there is a cycle in the linked list. Otherwise, return false.

Constraints:
• The number of the nodes in the list is in the range [0, 10^4].
• -10^5 <= Node.val <= 10^5
• pos is -1 or a valid index in the linked-list.
• Follow-up: Can you solve it using O(1) (i.e. constant) memory?
• Time Complexity Target: O(N).
• Auxiliary Space Complexity Target: O(1) in-place (no hash sets).

Benchmark Test Cases:
1. head = [3, 2, 0, -4], pos = 1 (tail connects to node index 1) -> Output: True
2. head = [1, 2], pos = 0 (tail connects to node index 0)        -> Output: True
3. head = [1], pos = -1 (no cycle)                              -> Output: False
4. head = [], pos = -1 (empty list)                             -> Output: False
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
def build_cycle_list(values: list[int], pos: int) -> Optional[ListNode]:
    """
    Helper: Builds a linked list from a Python list, and if pos >= 0,
    connects the tail's .next pointer to the node at index pos.
    """
    if not values:
        return None
    dummy = ListNode(0)
    curr = dummy
    nodes = []
    for v in values:
        new_node = ListNode(v)
        nodes.append(new_node)
        curr.next = new_node
        curr = curr.next

    # Connect tail to cycle entry if pos is valid
    if 0 <= pos < len(nodes):
        curr.next = nodes[pos]

    return dummy.next


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        Determine if the linked list has a cycle using Floyd's Tortoise & Hare.
        Archetype 3C: Relative Speed Gap (Closing distance by 1 step/tick).

        Args:
            head: Head of the singly linked list.
        Returns:
            True if there is a cycle, False otherwise.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        dummy = ListNode(0, head)
        slow = dummy
        fast = head

        while fast and fast.next:  ## because this is cycle it must be next !!
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        return False


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Cycle at index 1 [3 -> 2 -> 0 -> -4 -> (back to 2)]
    t1 = build_cycle_list([3, 2, 0, -4], pos=1)
    r1 = solver.hasCycle(t1)
    print(f"Test 1 | Got: {r1} | Expected: True | {'PASS' if r1 is True else 'FAIL'}")

    # Test 2: Two nodes cycle at index 0 [1 -> 2 -> (back to 1)]
    t2 = build_cycle_list([1, 2], pos=0)
    r2 = solver.hasCycle(t2)
    print(f"Test 2 | Got: {r2} | Expected: True | {'PASS' if r2 is True else 'FAIL'}")

    # Test 3: Single node without cycle [1]
    t3 = build_cycle_list([1], pos=-1)
    r3 = solver.hasCycle(t3)
    print(f"Test 3 | Got: {r3} | Expected: False | {'PASS' if r3 is False else 'FAIL'}")

    # Test 4: Empty list
    t4 = build_cycle_list([], pos=-1)
    r4 = solver.hasCycle(t4)
    print(f"Test 4 | Got: {r4} | Expected: False | {'PASS' if r4 is False else 'FAIL'}")
