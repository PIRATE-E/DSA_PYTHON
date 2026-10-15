"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #101 — Symmetric Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 2: Structural Properties
File:           08_lc101_symmetric_tree.py

Problem Statement:
    Given the root of a binary tree, check whether it is a mirror of itself
    (i.e., symmetric around its center).

Constraints:
    - The number of nodes in the tree is in the range [1, 1000].
    - -100 <= Node.val <= 100

Target Complexity:
    - Time:  O(N) where N is the total number of nodes (we visit each node once).
    - Space: O(H) where H is tree height for the recursion stack (O(log N) balanced, O(N) worst-case skewed).
==============================================================================
"""

from collections import deque
from operator import le
from turtle import right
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

        # Attach left child
        if idx < n and values[idx] is not None:
            curr.left = TreeNode(values[idx])
            queue.append(curr.left)
        idx += 1

        # Attach right child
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


def display_tree(root: TreeNode | None, title: str = "Tree Structure") -> None:
    """Renders the ASCII tree inside a rich panel."""
    if root is None:
        console.print(
            Panel("[dim italic]Empty Tree (None)[/]", title=title, border_style="red")
        )
        return

    tree_lines = format_tree_ascii(root)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


def display_mirror_pairs_diff(
    tree_input: list[int | None],
    expected: bool,
    actual: bool,
    passed: bool,
) -> None:
    """Displays a failure or success summary table contrasting expected vs actual."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input List", style="cyan")
    table.add_column("Expected", style="green")
    table.add_column("Actual", style="yellow" if passed else "red")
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
    Your implementation of LeetCode #101: Symmetric Tree.

    Architectural Hints & Invariants:
        - The Dual-Node Mirror Contract:
            A single root cannot check symmetry by itself. You must define a helper
            function that takes TWO nodes simultaneously: `t1` (from left side) and
            `t2` (from right side).
        - Base Case 1 (Both Empty):
            If both `t1` is None and `t2` is None: they mirror each other perfectly -> return True.
        - Base Case 2 (Asymmetry / Structural Mismatch):
            If exactly one of `t1` or `t2` is None: mirror symmetry is broken -> return False.
        - Base Case 3 (Value Mismatch):
            If `t1.val != t2.val`: values don't match across the fold -> return False.
        - Recursive Cross-Step (Outer & Inner Pairs):
            If values match, both sub-pairs must also be mirrors:
                1. Outers: t1.left with t2.right
                2. Inners: t1.right with t2.left
            Return True only if BOTH recursive calls return True.
    """

    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        """
        Determines whether a binary tree is symmetric around its center.

        Args:
            root: Root node of the binary tree.

        Returns:
            True if the tree is symmetric, False otherwise.
        """
        # TODO: Implement your solution here.
        # HINT: If not root: return True.
        #       Otherwise: launch your dual-node helper comparing (root.left, root.right).

        if not root:
            return True

        def is_mirror(left_b1: TreeNode | None, right_b2: TreeNode | None):

            ##NOTE:
            #  compare far left of branch 1 to far right of branch 2 then !!
            #  compare near right of branch 1 to near lect of branch 2

            r"""
                Title: The Cross-Fold Mirror Handshake

                                    │ Central Fold Line
                                    │
                              [ 1 ] │ [ 1 ]  (Root)
                             /      │      \
         far_left_b1   ──► [ 2 ]    │     [ 2 ] ◄── far_right_b2
                          /     \   │    /     \
                       [ 3 ]   [ 4 ]│ [ 4 ]   [ 3 ]
                         │       │  │   │       │
                         │       └──┼───┘       │  <-- near: t1.right (4) == t2.left (4)
                         └──────────┼───────────┘  <-- far: b1.left  (3) == b2.right (3)
                                    │



            """

            # 1. Both are empty leaves -> perfectly mirrored!
            if not left_b1 and not right_b2:
                return True

            # 2. Exactly one is empty -> structural asymmetry!
            if not left_b1 or not right_b2:
                return False

            # 3. Values don't match across the fold -> asymmetry!
            if left_b1.val != right_b2.val:
                return False

            ## now call it over recursion
            return is_mirror(left_b1.left, right_b2.right) and is_mirror(
                left_b1.right, right_b2.left
            )

        return is_mirror(root.left, root.right)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule("[bold cyan]LeetCode #101 — Symmetric Tree Benchmark Suite[/]")

    test_cases = [
        {
            "name": "Case 1: Standard Symmetric Tree [1, 2, 2, 3, 4, 4, 3]",
            "input": [1, 2, 2, 3, 4, 4, 3],
            "expected": True,
            "description": "Outer pair (3, 3) and inner pair (4, 4) all match.",
        },
        {
            "name": "Case 2: Structural Asymmetry [1, 2, 2, null, 3, null, 3]",
            "input": [1, 2, 2, None, 3, None, 3],
            "expected": False,
            "description": "Left node has right child 3, but right node has right child 3 (clone, not mirror).",
        },
        {
            "name": "Case 3: Value Asymmetry [1, 2, 2, 2, null, 2]",
            "input": [1, 2, 2, 2, None, 2],
            "expected": False,
            "description": "Inner and outer children structural imbalance and missing mirror partner.",
        },
        {
            "name": "Case 4: Single Node Tree [1]",
            "input": [1],
            "expected": True,
            "description": "A single root with no children is vacuously symmetric.",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        tree = build_tree_from_list(test["input"])
        display_tree(tree, title=f"Input Tree (Case {i})")

        actual = solver.isSymmetric(tree)
        passed = actual == test["expected"]

        if not passed:
            all_passed = False

        display_mirror_pairs_diff(
            tree_input=test["input"],
            expected=test["expected"],
            actual=actual,
            passed=passed,
        )

    console.rule()
    if all_passed:
        console.print("[bold green]🎉 ALL 4 BENCHMARK TESTS PASSED SUCCESSFULLY![/]\n")
    else:
        console.print(
            "[bold red]❌ SOME TESTS FAILED. Inspect the trace above and refine your logic.[/]\n"
        )


if __name__ == "__main__":
    run_benchmark()
