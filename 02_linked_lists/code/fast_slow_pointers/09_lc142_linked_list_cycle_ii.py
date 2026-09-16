"""
Problem: Linked List Cycle II (LeetCode #142)
Difficulty: Medium
Subpackage: 02_linked_lists/code/fast_slow_pointers/

Problem Statement:
Given the head of a linked list, return the node where the cycle begins.
If there is no cycle, return None.

There is a cycle in a linked list if there is some node in the list that can be reached
again by continuously following the next pointer. Internally, pos is used to denote the
index of the node that tail's next pointer is connected to (0-indexed). It is -1 if there
is no cycle. Note that pos is not passed as a parameter.

Do not modify the linked list.

Constraints:
• The number of the nodes in the list is in the range [0, 10^4].
• -10^5 <= Node.val <= 10^5
• pos is -1 or a valid index in the linked-list.
• Follow-up: Can you solve it using O(1) (i.e. constant) memory?
• Time Complexity Target: O(N).
• Auxiliary Space Complexity Target: O(1) in-place (no hash sets).

Benchmark Test Cases:
1. head = [3, 2, 0, -4], pos = 1 (tail connects to node index 1 with val=2) -> Output: Node(2)
2. head = [1, 2], pos = 0        (tail connects to node index 0 with val=1) -> Output: Node(1)
3. head = [1], pos = 0           (tail connects to itself with val=1)       -> Output: Node(1)
4. head = [1], pos = -1          (no cycle)                                 -> Output: None
5. head = [], pos = -1           (empty list)                              -> Output: None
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
def build_cycle_list(
    values: list[int], pos: int
) -> tuple[Optional[ListNode], Optional[ListNode]]:
    """
    Helper: Builds a linked list from a Python list, and if pos >= 0,
    connects the tail's .next pointer to the node at index pos.

    Returns:
        tuple of (head, expected_cycle_entry_node)
    """
    if not values:
        return None, None
    dummy = ListNode(0)
    curr = dummy
    nodes = []
    for v in values:
        new_node = ListNode(v)
        nodes.append(new_node)
        curr.next = new_node
        curr = curr.next

    expected_entry = None
    if 0 <= pos < len(nodes):
        expected_entry = nodes[pos]
        curr.next = expected_entry

    return dummy.next, expected_entry


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Find and return the exact node where the cycle begins.
        Archetype 3C: Floyd's Cycle Entrance Discovery (L1 = C - L2).

        Intuitive Mental Model:
        - L1 = runway distance from head to cycle entrance.
        - C  = total loop perimeter (number of nodes in cycle).
        - L2 = distance from entrance to the first meeting point.
        - C - L2 = remaining loop distance from meeting point to entrance.
        - Math Proof: 2*(L1 + L2) = L1 + L2 + C  ==>  L1 = C - L2.

        Protocol:
        1. Phase 1: fast (2x) and slow (1x) start at `head`. Detect collision.
           If fast or fast.next reaches None -> return None (no cycle).
        2. Phase 2: Reset slow = head, keep fast at collision point.
           Advance BOTH pointers at single speed (1x).
           The node where they collide is the cycle entrance!

        Args:
            head: Head of the singly linked list.
        Returns:
            The ListNode where cycle begins, or None if no cycle.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        print(head)
        slow = head
        fast = head

        has_cycle = False
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if has_cycle := (fast == slow):
                break

        print(
            f"meet **fast=={fast.val if fast else None}**slow=={slow.val if slow else None}"
        )
        if not has_cycle:
            # that means the above loop breakes because of fast = None or fast.next = None
            return None

        slow = head
        while fast != slow:
            slow = slow.next
            fast = fast.next

        print(
            f"enterance of cycle is **slow=={slow.val if slow else None }**fast=={fast.val if fast else None}"
        )
        return slow


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Standard cycle at index 1 [3 -> 2 -> 0 -> -4 -> (back to 2)]
    t1_head, t1_expected = build_cycle_list([3, 2, 0, -4], pos=1)
    r1 = solver.detectCycle(t1_head)
    print(
        f"Test 1 | Got: {r1.val if r1 else None} | Expected: {t1_expected.val if t1_expected else None} | "
        f"{'PASS' if r1 is t1_expected else 'FAIL'}"
    )
    #
    # Test 2: Two nodes cycle at index 0 [1 -> 2 -> (back to 1)]
    t2_head, t2_expected = build_cycle_list([1, 2], pos=0)
    r2 = solver.detectCycle(t2_head)
    print(
        f"Test 2 | Got: {r2.val if r2 else None} | Expected: {t2_expected.val if t2_expected else None} | "
        f"{'PASS' if r2 is t2_expected else 'FAIL'}"
    )

    # Test 3: Single node cycle to itself [1 -> (back to 1)]
    t3_head, t3_expected = build_cycle_list([1], pos=0)
    r3 = solver.detectCycle(t3_head)
    print(
        f"Test 3 | Got: {r3.val if r3 else None} | Expected: {t3_expected.val if t3_expected else None} | "
        f"{'PASS' if r3 is t3_expected else 'FAIL'}"
    )

    # Test 4: Single node without cycle [1 -> None]
    t4_head, t4_expected = build_cycle_list([1], pos=-1)
    r4 = solver.detectCycle(t4_head)
    print(
        f"Test 4 | Got: {r4} | Expected: {t4_expected} | "
        f"{'PASS' if r4 is t4_expected else 'FAIL'}"
    )

    # Test 5: Empty list []
    t5_head, t5_expected = build_cycle_list([], pos=-1)
    r5 = solver.detectCycle(t5_head)
    print(
        f"Test 5 | Got: {r5} | Expected: {t5_expected} | "
        f"{'PASS' if r5 is t5_expected else 'FAIL'}"
    )
