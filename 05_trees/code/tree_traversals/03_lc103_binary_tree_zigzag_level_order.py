"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #103 — Binary Tree Zigzag Level Order Traversal
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 1: Traversals (BFS / Alternating Direction)
File:           03_lc103_binary_tree_zigzag_level_order.py

Problem Statement:
    Given the root of a binary tree, return the zigzag level order traversal of
    its nodes' values. (i.e., from left to right, then right to left for the next
    level and alternate between).

Constraints:
    - The number of nodes in the tree is in the range [0, 2000].
    - -100 <= Node.val <= 100

Target Complexity:
    - Time:  O(N) where N is the total number of nodes in the tree.
    - Space: O(W) where W is the maximum width of the tree (O(N) in worst case).
==============================================================================
"""

from calendar import c
from collections import deque
from operator import le
from typing import Optional
from unittest import result
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
class TreeNode:
    """Definition for a binary tree node."""

    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def build_tree_from_list(values: list[int | None]) -> TreeNode | None:
    """Reconstructs a binary tree from a LeetCode-style level-order list."""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    idx = 1
    n = len(values)

    while queue and idx < n:
        curr = queue.popleft()

        if idx < n and values[idx] is not None:
            curr.left = TreeNode(values[idx])
            queue.append(curr.left)
        idx += 1

        if idx < n and values[idx] is not None:
            curr.right = TreeNode(values[idx])
            queue.append(curr.right)
        idx += 1

    return root


def format_tree_ascii(
    root: TreeNode | None, prefix: str = "", is_left: bool = True
) -> list[str]:
    """Recursively formats a tree into an ASCII box-drawing visual representation."""
    if root is None:
        return []

    lines = []
    connector = "└── (R) " if not is_left else "├── (L) "
    if not prefix:
        lines.append(f"[bold cyan]Root:[/] [bold yellow][{root.val}][/]")
    else:
        branch = f"[dim]{prefix}{connector}[/]"
        lines.append(f"{branch}[bold yellow][{root.val}][/]")

    child_prefix = prefix + ("    " if not is_left else "│   ")
    left_lines = format_tree_ascii(root.left, child_prefix, True) if root.left else []
    right_lines = (
        format_tree_ascii(root.right, child_prefix, False) if root.right else []
    )

    if root.left and not root.right:
        lines.extend(left_lines)
        lines.append(f"[dim]{child_prefix}└── (R) [/][dim italic]None[/]")
    elif root.right and not root.left:
        lines.append(f"[dim]{child_prefix}├── (L) [/][dim italic]None[/]")
        lines.extend(right_lines)
    else:
        lines.extend(left_lines)
        lines.extend(right_lines)

    return lines


def display_tree(root: TreeNode | None, title: str = "Input Tree") -> None:
    """Renders the ASCII tree inside a rich panel."""
    if root is None:
        console.print(
            Panel("[dim italic]Empty Tree (None)[/]", title=title, border_style="dim")
        )
        return

    tree_lines = format_tree_ascii(root)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


def display_zigzag_diff(
    tree_input: list[int | None],
    expected: list[list[int]],
    actual: list[list[int]],
    passed: bool,
) -> None:
    """Displays a failure or success summary table contrasting expected vs actual."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input List", style="cyan")
    table.add_column("Expected Zigzag", style="green")
    table.add_column("Actual Zigzag", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")

    table.add_row(
        str(tree_input),
        str(expected),
        str(actual),
        status_style,
    )
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class Solution:
    """
    Your implementation of LeetCode #103: Binary Tree Zigzag Level Order Traversal.

    Architectural Hints & Invariants:
        1. Boundary / Base Case:
           - What if `root` is None (empty tree)?
           - Return an empty list: `[]`.

        2. Main FIFO Queue Engine (DO NOT MUTATE THE ENQUEUE ORDER):
           - The primary traversal queue STILL pops from left and enqueues children
             left-then-right at the back: `queue = deque([root])`.
           - WARNING: Never reverse the order in which children enter `queue`.
             The main queue maintains spatial ground truth!

        3. Direction Toggle State Machine:
           - Maintain a direction indicator (e.g., `left_to_right = True` or level depth index).
           - Outer loop: `while queue:`
               a. Freeze current level width: `level_size = len(queue)`
               b. Initialize level accumulator:
                  - Approach A (Deque accumulator): `level = deque()`
                    If `left_to_right`: `level.append(curr.val)` (push to right)
                    Else: `level.appendleft(curr.val)` (push to front)
                    Cast to list when done: `result.append(list(level))`
                  - Approach B (List reversal): `level = []`
                    Append `curr.val` normally.
                    After inner loop: `if not left_to_right: level.reverse()`
                    Append to result: `result.append(level)`
               c. Toggle the direction flag for the next tier:
                  `left_to_right = not left_to_right`

        4. Termination:
           - Once `queue` is empty, return `result`.
    """

    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        # ====================================================================
        # TODO: Implement your solution here.
        # ====================================================================

        ## strategy
        # go down level by level in each (distinct) level of queue toggle the flag !!
        # the flag :- would be responsible for left to right append or :: not the right or left child but
        # instead order of current level list (same_level) which would be append in the final (result) of all levels !!
        #
        #

        if not root:
            return []

        result: list[list[int]] = []

        level_queue = deque([root])

        ## on true (right -> left) on false (left -> right)
        zig_zag_flag = False
        while level_queue:
            same_level: list[int] = []

            level_q_len = len(level_queue)

            for l in range(level_q_len):
                curr_n = level_queue.popleft()
                same_level.append(curr_n.val)

                ## grab flag !!

                if curr_n.left:
                    level_queue.append(curr_n.left)
                if curr_n.right:
                    level_queue.append(curr_n.right)

            # now the left and right childs are popugated in the queue !!
            # revers the same_level list

            if zig_zag_flag:
                same_level.reverse()

            ## toggle !!
            zig_zag_flag = not zig_zag_flag

            result.append(same_level)

        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule(
        "[bold cyan]LeetCode #103 — Binary Tree Zigzag Level Order Benchmark[/]"
    )

    test_cases = [
        {
            "name": "Case 1: Standard Balanced Multi-Level Tree",
            "input": [3, 9, 20, None, None, 15, 7],
            "expected": [[3], [20, 9], [15, 7]],
            "description": "L0 (L->R): [3], L1 (R->L): [20, 9], L2 (L->R): [15, 7].",
        },
        {
            "name": "Case 2: Single Node Tree",
            "input": [1],
            "expected": [[1]],
            "description": "A single root node should return [[1]].",
        },
        {
            "name": "Case 3: Empty Tree",
            "input": [],
            "expected": [],
            "description": "An empty root (None) must return [].",
        },
        {
            "name": "Case 4: Complete 3-Level Binary Tree",
            "input": [1, 2, 3, 4, 5, 6, 7],
            "expected": [[1], [3, 2], [4, 5, 6, 7]],
            "description": "Alternating sweeps across 3 full levels: [1], [3, 2], [4, 5, 6, 7].",
        },
        {
            "name": "Case 5: Asymmetric Tree with Missing Children",
            "input": [1, 2, 3, 4, None, None, 5],
            "expected": [[1], [3, 2], [4, 5]],
            "description": "L0: [1], L1 (R->L): [3, 2], L2 (L->R): [4, 5].",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        tree = build_tree_from_list(test["input"])
        display_tree(tree, title=f"Input Tree (Case {i})")

        actual = solver.zigzagLevelOrder(tree)
        passed = actual == test["expected"]

        if not passed:
            all_passed = False

        display_zigzag_diff(
            tree_input=test["input"],
            expected=test["expected"],
            actual=actual,
            passed=passed,
        )

    console.rule()
    if all_passed:
        console.print("[bold green]🎉 ALL 5 BENCHMARK TESTS PASSED SUCCESSFULLY![/]\n")
    else:
        console.print(
            "[bold red]❌ SOME TESTS FAILED (or method is still 'pass'). Inspect the diff above and implement your logic.[/]\n"
        )


if __name__ == "__main__":
    run_benchmark()
