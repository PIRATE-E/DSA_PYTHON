"""
Problem: Flatten a Multilevel Doubly Linked List (LeetCode #430)
Difficulty: Medium
Subpackage: 02_linked_lists/code/doubly_linked_list/

Problem Statement:
You are given a doubly linked list, which contains nodes that have a next pointer,
a previous pointer, and an additional child pointer. This child pointer may or may
not point to a separate doubly linked list, also containing these special nodes.
These child lists may have one or more children of their own, and so on, to produce
a multilevel data structure as shown in the examples.

Given the head of the first level of the list, flatten the list so that all the nodes
appear in a single-level, doubly linked list. Let curr be a node with a child list.
The nodes in the child list should appear after curr and before curr.next in the
flattened list.

Return the head of the flattened list. The nodes in the list must have all of their
child pointers set to null / None.

Constraints:
• The number of Nodes will not exceed 1000.
• 1 <= Node.val <= 10^5
• In-place requirement: Modifying existing node pointers without allocating a new list.
• Time Complexity Target: O(N) where N is total nodes across all levels.
• Auxiliary Space Target: O(1) in-place pointer rewiring.

Benchmark Test Cases:
Refer to Section 4 for complete trace execution.
"""

from typing import Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

cs = Console()


# ==============================================================================
# 🛑 SECTION 1: MULTILEVEL DOUBLY LINKED LIST NODE DEFINITION (DO NOT MODIFY)
# ==============================================================================
class Node:
    def __init__(
        self,
        val: int,
        prev: Optional["Node"] = None,
        next: Optional["Node"] = None,
        child: Optional["Node"] = None,
    ):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child

    def __repr__(self) -> str:
        return f"Node({self.val})"


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS HELPERS (DO NOT MODIFY / OFFLINE RUNNER ONLY)
# ==============================================================================
def create_doubly_list(vals: list[int]) -> tuple[Optional[Node], dict[int, Node]]:
    """Creates a standard doubly linked list from values and returns (head, node_map)."""
    if not vals:
        return None, {}

    head = Node(vals[0])
    node_map = {vals[0]: head}
    curr = head

    for v in vals[1:]:
        new_node = Node(v)
        curr.next = new_node
        new_node.prev = curr
        curr = new_node
        node_map[v] = curr

    return head, node_map


def to_list_forward(head: Optional[Node]) -> list[int]:
    """Walks forward from head to tail collecting node values."""
    vals = []
    curr = head
    while curr:
        vals.append(curr.val)
        curr = curr.next
    return vals


def validate_dll_integrity(head: Optional[Node]) -> tuple[bool, str]:
    """
    Validates the 3 mandatory structural contracts of a flattened DLL:
    1. Child Pointers Cleared: Every node.child must be None.
    2. Forward-Backward Symmetry: If node.next exists, node.next.prev must be node.
    3. Bidirectional Reversibility: Backward walk from tail must match forward walk reversed.
    """
    if not head:
        return True, "Empty list is valid."

    curr = head
    tail = None
    visited = set()

    while curr:
        if id(curr) in visited:
            return False, f"Cycle detected at Node({curr.val})!"
        visited.add(id(curr))

        # Check Invariant 1: Child pointer must be dismantled
        if curr.child is not None:
            return False, f"Node({curr.val}) still has a non-null child pointer!"

        # Check Invariant 2: Symmetry
        if curr.next:
            if curr.next.prev is not curr:
                return (
                    False,
                    f"Broken link: Node({curr.val}).next.prev does NOT point back to Node({curr.val})!",
                )
        else:
            tail = curr

        curr = curr.next

    # Check Invariant 3: Backward walk from tail
    backward_vals = []
    curr = tail
    while curr:
        backward_vals.append(curr.val)
        curr = curr.prev

    forward_vals = to_list_forward(head)
    if backward_vals != forward_vals[::-1]:
        return (
            False,
            "Backward traversal from tail does not match reversed forward traversal!",
        )

    return (
        True,
        "All structural invariants verified (child=None, symmetry, reversibility).",
    )


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    """
    Flatten a Multilevel Doubly Linked List (LeetCode #430).

    The Accordion Unfold Strategy (O(1) Space):
    1. Walk curr through the list node-by-node.
    2. If curr.child is not None:
       - Save nxt_bak = curr.next
       - Find child_tail by scanning from curr.child to its end (where next is None)
       - Splice child_tail to nxt_bak:
           child_tail.next = nxt_bak
           if nxt_bak: nxt_bak.prev = child_tail
       - Splice curr to curr.child:
           curr.next = curr.child
           curr.child.prev = curr
       - Dismantle downward switch:
           curr.child = None  <-- CRITICAL!
    3. Advance curr = curr.next (stepping 1 node at a time naturally visits any nested children!)
    4. Return head.
    """

    def flatten(self, head: Optional[Node]) -> Optional[Node]:
        # 👇 WRITE YOUR IMPLEMENTATION HERE 👇
        curr = head
        while curr:
            next_node = curr.next
            child_curr = curr.child
            while child_curr:
                if child_curr.prev == None:
                    ## attach that to the parent curr and parent to child's head
                    child_curr.prev = curr
                    curr.next = curr.child
                    # print(f"child-head=={child_curr.val}->parent-curr=={curr.val}")

                if child_curr.next == None:
                    # attach to next of parent curr and make it None
                    child_curr.next = next_node
                    if next_node and next_node.prev:
                        next_node.prev = child_curr
                    # set the child None
                    curr.child = None
                    child_curr = None
                    continue
                # move the child forward !!
                child_curr = child_curr.next
            curr = curr.next
        return head


# ==============================================================================
# 🧪 SECTION 4: BENCHMARK TEST SUITE (OFFLINE RUNNER)
# ==============================================================================
def run_benchmark_tests():
    cs.print(
        Panel.fit(
            "[bold cyan]LeetCode #430: Flatten a Multilevel Doubly Linked List[/bold cyan]\n"
            "[dim]Verifying Accordion Unfold, Child Pointer Dismantling & Bidirectional Symmetry[/dim]",
            border_style="cyan",
        )
    )

    sol = Solution()
    table = Table(title="Test Execution Summary", show_lines=True)
    table.add_column("Test Case", justify="center", style="bold")
    table.add_column("Description", justify="left")
    table.add_column("Expected Output", justify="center", style="green")
    table.add_column("Actual Output", justify="center")
    table.add_column("Integrity Check", justify="center")
    table.add_column("Status", justify="center")

    all_passed = True

    # -------------------------------------------------------------------------
    # Test 1: Standard 3-Level Hierarchy (LeetCode Example 1)
    # Level 1: 1 <-> 2 <-> 3 <-> 4 <-> 5 <-> 6
    # Level 2:             7 <-> 8 <-> 9 <-> 10  (child of 3)
    # Level 3:                   11 <-> 12       (child of 8)
    # Expected: [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6]
    # -------------------------------------------------------------------------
    h1, m1 = create_doubly_list([1, 2, 3, 4, 5, 6])
    h2, m2 = create_doubly_list([7, 8, 9, 10])
    h3, m3 = create_doubly_list([11, 12])
    m1[3].child = h2
    m2[8].child = h3

    res1 = sol.flatten(h1)
    out1 = to_list_forward(res1)
    exp1 = [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6]
    ok_struct1, msg1 = validate_dll_integrity(res1)
    p1 = (out1 == exp1) and ok_struct1
    all_passed = all_passed and p1
    table.add_row(
        "Test 1",
        "3-Level Hierarchy (LC Ex 1)",
        str(exp1),
        str(out1),
        "[green]VALID[/green]" if ok_struct1 else f"[red]{msg1}[/red]",
        "[bold green]PASSED[/bold green]" if p1 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 2: Simple 2-Level Splicing (LeetCode Example 2)
    # Level 1: 1 <-> 2
    # Level 2: 3 (child of 1)
    # Expected: [1, 3, 2]
    # -------------------------------------------------------------------------
    h2_1, m2_1 = create_doubly_list([1, 2])
    h2_2, m2_2 = create_doubly_list([3])
    m2_1[1].child = h2_2

    res2 = sol.flatten(h2_1)
    out2 = to_list_forward(res2)
    exp2 = [1, 3, 2]
    ok_struct2, msg2 = validate_dll_integrity(res2)
    p2 = (out2 == exp2) and ok_struct2
    all_passed = all_passed and p2
    table.add_row(
        "Test 2",
        "Simple 2-Level Splicing",
        str(exp2),
        str(out2),
        "[green]VALID[/green]" if ok_struct2 else f"[red]{msg2}[/red]",
        "[bold green]PASSED[/bold green]" if p2 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 3: Empty List
    # Expected: []
    # -------------------------------------------------------------------------
    res3 = sol.flatten(None)
    out3 = to_list_forward(res3)
    exp3 = []
    ok_struct3, msg3 = validate_dll_integrity(res3)
    p3 = (out3 == exp3) and ok_struct3
    all_passed = all_passed and p3
    table.add_row(
        "Test 3",
        "Empty List",
        str(exp3),
        str(out3),
        "[green]VALID[/green]" if ok_struct3 else f"[red]{msg3}[/red]",
        "[bold green]PASSED[/bold green]" if p3 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 4: Flat List (Zero Children)
    # Level 1: 10 <-> 20 <-> 30
    # Expected: [10, 20, 30]
    # -------------------------------------------------------------------------
    h4, _ = create_doubly_list([10, 20, 30])
    res4 = sol.flatten(h4)
    out4 = to_list_forward(res4)
    exp4 = [10, 20, 30]
    ok_struct4, msg4 = validate_dll_integrity(res4)
    p4 = (out4 == exp4) and ok_struct4
    all_passed = all_passed and p4
    table.add_row(
        "Test 4",
        "Already Flat (Zero Children)",
        str(exp4),
        str(out4),
        "[green]VALID[/green]" if ok_struct4 else f"[red]{msg4}[/red]",
        "[bold green]PASSED[/bold green]" if p4 else "[bold red]FAILED[/bold red]",
    )

    # -------------------------------------------------------------------------
    # Test 5: Child at Terminal Tail Node (curr.next is None trap)
    # Level 1: 1 <-> 2
    # Level 2:       3 <-> 4 (child of 2)
    # Expected: [1, 2, 3, 4]
    # -------------------------------------------------------------------------
    h5_1, m5_1 = create_doubly_list([1, 2])
    h5_2, m5_2 = create_doubly_list([3, 4])
    m5_1[2].child = h5_2

    res5 = sol.flatten(h5_1)
    out5 = to_list_forward(res5)
    exp5 = [1, 2, 3, 4]
    ok_struct5, msg5 = validate_dll_integrity(res5)
    p5 = (out5 == exp5) and ok_struct5
    all_passed = all_passed and p5
    table.add_row(
        "Test 5",
        "Child at Terminal Tail (curr.next=None)",
        str(exp5),
        str(out5),
        "[green]VALID[/green]" if ok_struct5 else f"[red]{msg5}[/red]",
        "[bold green]PASSED[/bold green]" if p5 else "[bold red]FAILED[/bold red]",
    )

    cs.print(table)
    if all_passed:
        cs.print(
            "\n[bold green]🎉 ALL 5 BENCHMARK TEST CASES PASSED SUCCESSFULLY![/bold green]\n"
        )
    else:
        cs.print(
            "\n[bold yellow]⚠️ SOME BENCHMARK TESTS FAILED OR HAVE NOT BEEN IMPLEMENTED YET.[/bold yellow]\n"
        )


if __name__ == "__main__":
    run_benchmark_tests()
