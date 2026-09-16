"""
Problem: Reverse Linked List II (LeetCode #92)
Difficulty: Medium
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
Given the head of a singly linked list and two integers left and right where left <= right,
reverse the nodes of the list from position left to position right, and return the reversed list.

Constraints:
• The number of nodes in the list is n.
• 1 <= n <= 500
• -500 <= Node.val <= 500
• 1 <= left <= right <= n
• Follow-up: Could you do it in one pass?
• Time Complexity Target: O(N) single pass.
• Auxiliary Space Complexity Target: O(1) in-place pointer splicing.

Benchmark Test Cases:
1. head = [1, 2, 3, 4, 5], left = 2, right = 4 -> Output: [1, 4, 3, 2, 5]
2. head = [5], left = 1, right = 1             -> Output: [5]
3. head = [1, 2, 3], left = 1, right = 2       -> Output: [2, 1, 3]  (Reverses head!)
"""

from operator import ne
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

    def reverse(self, start: ListNode, left_of_start_bak: ListNode, up_to: int):
        """
        get the start and reverse upto !! the upto !!
        so start would to last upto the node which is the upto actually refers !!

        [20]  -->  [40]  -->  [55] --> [60]    ..........
         ^
        start !!  --n is 4

        ---- mid journey  ---
        [20]  -->  [40]  -->  [55] --> [60]    ..........
         ^
        start                           ^
                                       nth

        --- now the arrangement is ----

        [60] --> [55] --> [40] --> [20]
         ^
        start                       ^
                                   nth


        -----
        for doing this we need bak !! previous node of the start so we would get from the caller !!
        """
        # right_of_right_bak = self.get_upcomming_node(up_to + 1, start)
        # current_curr_bak = start
        # current_curr_bak.next = right_of_right_bak  ## connect the right of the last window to the current left !! of curr
        # print("right_of_right_bak==", right_of_right_bak.val)

        while up_to != 0 and start:
            next_node = start.next
            ## ^ grab the next of start
            start.next = next_node.next
            ## ^ point the start to the next of the next making the next unplugged
            next_node.next = left_of_start_bak.next
            ## ^ next of start now points to start
            left_of_start_bak.next = next_node
            ## ^ left bak is now points the next of the start !!
            up_to -= 1

        print(left_of_start_bak)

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

    def reverseBetween(
        self, head: Optional[ListNode], left: int, right: int
    ) -> Optional[ListNode]:
        """
        ----
        startegy interate over the linked list track the postion of only !! current as start
        when the start points exactly on th !! left make it pass to the helper !!
        made him to actually pass upto next :- start - right !!

        it would reverse the linked list gonna pass the head !! attach to the bak (one previous node) of the start
        ----
        Reverse the nodes of the list from position left to position right in a single pass.
        Archetype 2B: In-Place Subsegment Reversal (Head-Insertion Technique).

        Args:
            head: Head of the singly linked list.
            left: 1-based start index of subsegment to reverse.
            right: 1-based end index of subsegment to reverse.
        Returns:
            The head of the modified linked list.
        """
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇

        # left -= 1  ## accurate postion of the left
        # right -= 1  ## accurate postion of the right
        # used the start_inx = 1 instead this is more accurate

        dummy = ListNode(0, head)
        print(dummy, f"left={left}**right={right}")
        start_inx = 1
        curr = head
        left_of_start_bak = dummy

        while left_of_start_bak and curr and start_inx < left:
            left_of_start_bak = left_of_start_bak.next
            curr = curr.next
            start_inx += 1
        ### because of re arrangement the further list could get lost after the right !! because now right becomes left and lett becomes right

        print(
            f"found the start | left=={curr.val} **left_of_start_bak=={left_of_start_bak.val}",
            f"**reverse upto=={right - start_inx}",
            f"**right=={self.get_upcomming_node(right - start_inx, curr).val}",
        )
        ## reached where to the left !!
        if not curr or not left_of_start_bak:
            return head
        self.reverse(
            curr, left_of_start_bak, right - start_inx
        )  ## set the next of curr to the reversed window of left right
        print(head)
        return dummy.next


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    from rich.pretty import pprint

    solver = Solution()

    # Test 1: Standard interior subsegment [2..4]
    t1 = build_list([1, 2, 3, 4, 5])
    r1 = solver.reverseBetween(t1, 2, 4)
    pprint(
        f"Test 1 | Got: {to_list(r1)} | Expected: [1, 4, 3, 2, 5] | {'PASS' if to_list(r1) == [1, 4, 3, 2, 5] else 'FAIL'}"
    )

    # Test 2: Single node subsegment [1..1]
    t2 = build_list([5])
    r2 = solver.reverseBetween(t2, 1, 1)
    pprint(
        f"Test 2 | Got: {to_list(r2)} | Expected: [5] | {'PASS' if to_list(r2) == [5] else 'FAIL'}"
    )
    #
    # Test 3: Subsegment includes head [1..2]
    t3 = build_list([1, 2, 3])
    r3 = solver.reverseBetween(t3, 1, 2)
    pprint(
        f"Test 3 | Got: {to_list(r3)} | Expected: [2, 1, 3] | {'PASS' if to_list(r3) == [2, 1, 3] else 'FAIL'}"
    )
