"""
Problem: Palindrome Linked List (LeetCode #234)
Difficulty: Easy / Medium
Subpackage: 02_linked_lists/code/fast_slow_pointers/

Problem Statement:
Given the head of a singly linked list, return true if it is a palindrome or false otherwise.

Constraints:
• The number of nodes in the list is in the range [1, 10^5].
• 0 <= Node.val <= 9
• Follow-up: Could you do it in O(n) time and O(1) space?
• Time Complexity Target: O(N) single pass.
• Auxiliary Space Target: O(1) in-place (no array conversion or extra heap memory).

Benchmark Test Cases:
1. head = [1, 2, 2, 1]       -> Output: True  (Even palindrome)
2. head = [1, 2, 3, 2, 1]    -> Output: True  (Odd palindrome)
3. head = [1, 2]             -> Output: False (Even non-palindrome)
4. head = [1, 2, 3]          -> Output: False (Odd non-palindrome)
5. head = [1]                -> Output: True  (Single node palindrome)
6. head = [1, 1]             -> Output: True  (Two identical nodes)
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
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        """
        Determine if a singly linked list is a palindrome in O(N) time and O(1) space.
        Composite Pattern: Hare & Tortoise Midpoint + In-Place Reversal + Caliper Compare.

        The 4-Step Pipeline:
        1. Base Case: If not head or not head.next -> return True.
        2. Step 1 (Find End of First Half):
           Use fast/slow pointers: while fast.next and fast.next.next:
           slow lands on the last node of the first half.
        3. Step 2 (Reverse Second Half):
           Reverse the sublist starting from slow.next in-place using prev/curr/nxt.
           New head of reversed half is `prev`.
        4. Step 3 (Caliper Two-Pointer Match):
           Compare p1 = head and p2 = prev node-by-node.
           If any p1.val != p2.val -> return False.
        5. Step 4 (SDE Hygiene - List Restoration):
           Re-reverse the second half back to its original orientation before returning!

        Args:
            head: Head of the singly linked list.
        Returns:
            True if palindrome, False otherwise.

        ## strategy -->
        maintain slow (1x speed) and fast (2x speed)
        maintain start_inx the starting point of comparison of hypothetical 2nd linked list
        note that point to make the reverse the fast onwards to null !! then
        compare with the slow !!
        iteratevily !!
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇

        print(head)
        start_inx = 0
        slow = head
        fast = head

        # edge cases according to the leetcode
        if not head:
            return True
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            start_inx += 1

        print(
            f"**fast=={fast.val if fast else None}**slow=={slow.val if slow else None}**mid_point=={start_inx}"
        )
        mid_point = slow  ## the new start of the linked list !!
        # reverse !!
        prev = None  ##
        while mid_point:
            next_node = mid_point.next
            mid_point.next = prev
            prev = mid_point
            mid_point = next_node
        slow = prev
        print(f"reversed !! {slow}")

        while start_inx:
            ## compare if ok good and start -= 1
            if not head.val == slow.val:
                return False
            else:
                start_inx -= 1
                head = head.next
                slow = slow.next
        return True


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    # Test 1: Even palindrome [1, 2, 2, 1]
    t1 = build_list([1, 2, 2, 1])
    r1 = solver.isPalindrome(t1)
    print(f"Test 1 | Got: {r1} | Expected: True | {'PASS' if r1 is True else 'FAIL'}")
    #
    # Test 2: Odd palindrome [1, 2, 3, 2, 1]
    t2 = build_list([1, 2, 3, 2, 1])
    r2 = solver.isPalindrome(t2)
    print(f"Test 2 | Got: {r2} | Expected: True | {'PASS' if r2 is True else 'FAIL'}")

    # Test 3: Even non-palindrome [1, 2]
    t3 = build_list([1, 2])
    r3 = solver.isPalindrome(t3)
    print(f"Test 3 | Got: {r3} | Expected: False | {'PASS' if r3 is False else 'FAIL'}")

    # Test 4: Odd non-palindrome [1, 2, 3]
    t4 = build_list([1, 2, 3])
    r4 = solver.isPalindrome(t4)
    print(f"Test 4 | Got: {r4} | Expected: False | {'PASS' if r4 is False else 'FAIL'}")

    # Test 5: Single node [1]
    t5 = build_list([1])
    r5 = solver.isPalindrome(t5)
    print(f"Test 5 | Got: {r5} | Expected: True | {'PASS' if r5 is True else 'FAIL'}")

    # Test 6: Two identical nodes [1, 1]
    t6 = build_list([1, 1])
    r6 = solver.isPalindrome(t6)
    print(f"Test 6 | Got: {r6} | Expected: True | {'PASS' if r6 is True else 'FAIL'}")

    # Test 7: SDE Integrity Test (List Topology Restored)
    t7_orig = [1, 2, 2, 1]
    t7 = build_list(t7_orig)
    _ = solver.isPalindrome(t7)
    restored = to_list(t7) == t7_orig
    print(
        f"Test 7 (SDE Hygiene: Restored) | {'PASS' if restored else 'WARN (List not restored)'}"
    )
