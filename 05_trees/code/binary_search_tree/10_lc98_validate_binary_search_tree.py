"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #98 — Validate Binary Search Tree
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 3: Binary Search Tree (BST) Mechanics
File:           10_lc98_validate_binary_search_tree.py

Problem Statement:
    Given the root of a binary tree, determine if it is a valid binary search tree (BST).

    A valid BST is defined as follows:
    - The left subtree of a node contains only nodes with keys strictly less than the node's key.
    - The right subtree of a node contains only nodes with keys strictly greater than the node's key.
    - Both the left and right subtrees must also be binary search trees.

Constraints:
    - The number of nodes in the tree is in the range [1, 10^4].
    - -2^31 <= Node.val <= 2^31 - 1

Target Complexity:
    - Time:  O(N) where N is the number of nodes in the tree (each node visited once).
    - Space: O(H) auxiliary space on call stack where H is the height of the tree.
             - O(log N) on a balanced binary tree.
             - O(N) on a skewed degenerate tree.
==============================================================================
"""

from collections import deque
from operator import le
from typing import Optional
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


def display_validation_diff(
    tree_input: list[int | None],
    expected: bool,
    actual: bool,
    passed: bool,
    notes: str = "",
) -> None:
    """Displays a verification summary table contrasting expected vs actual validity."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input Tree (Level Order)", style="cyan")
    table.add_column("Expected IsValid", style="green")
    table.add_column("Actual IsValid", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")
    table.add_column("Diagnostic Notes", style="dim")

    table.add_row(
        str(tree_input),
        str(expected),
        str(actual),
        status_style,
        notes,
    )
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class Solution:
    """
    Your implementation of LeetCode #98: Validate Binary Search Tree.

    Architectural Hints & Invariants:
        1. The Local Check Trap (The Fatal Anti-Pattern):
           - Only checking `node.left.val < node.val < node.right.val` FAILS!
           - Consider:
                    [ 5 ]
                   /     \\
                 [ 1 ]   [ 4 ]
                        /     \\
                      [ 3 ]   [ 6 ]
           - Local check on node 4 passes (3 < 4 < 6), but node 3 is in the RIGHT
             subtree of 5, violating 5's invariant (all nodes in right must be > 5)!

        2. The Global Range-Bounding Invariant:
           - Every node must fall strictly inside an ancestral interval:
                 lower < node.val < upper
           - Global Root starts with interval: (-inf, +inf).
           - When stepping LEFT:
             * The current node's value becomes the new UPPER bound!
             * Range becomes: (lower, node.val)
           - When stepping RIGHT:
             * The current node's value becomes the new LOWER bound!
             * Range becomes: (node.val, upper)
           - If ANY node fails `lower < node.val < upper`, return False immediately!

        3. Inorder Traversal Alternative (Monotonicity Law):
           - An Inorder traversal (Left -> Node -> Right) of a valid BST ALWAYS
             produces a strictly monotonically increasing sequence.
           - Track `prev_val`. At each node, verify `node.val > prev_val`.
    """

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # ====================================================================
        # TODO: Implement your solution here.
        # Follow either the Ancestral Range-Bounding helper or Inorder check.
        # ====================================================================
        """
        strategy :-
            maintain range relationship of !!! (ls<curr<gr) line of checks !!
            do them Recursively using top-down pre order
            first validate [root] !! passed from isValidBST to helper closure !!
            then if the condition of root and every node is true !!
            return the sub tree traversed Recursive result !! of (left and right) !!
        """

        ## first do pre order traversal node --> left --> right !!
        if not root:
            return True

        ls = float("-inf")
        gr = float("+inf")

        def valid_relation(ls: float, curr: TreeNode | None, gr: float) -> bool:
            if not curr:
                return True

            condtion = ls < curr.val < gr
            if not condtion:
                return False

            return valid_relation(ls, curr.left, curr.val) and valid_relation(
                curr.val, curr.right, gr
            )

        return valid_relation(ls, root, gr)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule("[bold cyan]LeetCode #98 — Validate Binary Search Tree Benchmark[/]")

    test_cases = [
        {
            "name": "Case 1: Standard Valid Balanced BST",
            "tree": [2, 1, 3],
            "expected": True,
            "description": "Simple valid BST: 1 < 2 < 3.",
        },
        {
            "name": "Case 2: Classic Right-Subtree Ancestor Violation",
            "tree": [5, 1, 4, None, None, 3, 6],
            "expected": False,
            "description": "Node 4 has left child 3; locally valid (3 < 4), but globally 3 is in right subtree of 5 (3 < 5 violates root bound).",
        },
        {
            "name": "Case 3: Duplicate Value Violation (Strict Inequality)",
            "tree": [2, 2, 2],
            "expected": False,
            "description": "BST requires strict inequality: left < root < right. Equal values are invalid.",
        },
        {
            "name": "Case 4: Single Node (Trivial BST)",
            "tree": [10],
            "expected": True,
            "description": "A single node with no children satisfies all invariants trivially.",
        },
        {
            "name": "Case 5: Extreme 32-Bit Integer Boundary Values",
            "tree": [-2147483648, None, 2147483647],
            "expected": True,
            "description": "Root is INT_MIN with right child INT_MAX. Valid when bounds initialized to +/- infinity.",
        },
        {
            "name": "Case 6: Deep Left Ancestor Violation",
            "tree": [5, 4, 6, None, None, 3, 7],
            "expected": False,
            "description": "Node 3 is in right subtree of 5, violating lower bound 5.",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        root = build_tree_from_list(test["tree"])
        display_tree(root, title=f"Input BST ({test['name']})")

        actual = solver.isValidBST(root)
        passed = actual == test["expected"]
        if not passed:
            all_passed = False

        display_validation_diff(
            tree_input=test["tree"],
            expected=test["expected"],
            actual=actual,
            passed=passed,
            notes=test["description"],
        )

    console.print("\n" + "─" * 80)
    if all_passed:
        console.print("[bold green]🎉 ALL 6 BENCHMARK TESTS PASSED SUCCESSFULLY![/]\n")
    else:
        console.print(
            "[bold red]❌ SOME BENCHMARK TESTS FAILED. Check the diagnostic panels above.[/]\n"
        )


if __name__ == "__main__":
    run_benchmark()
