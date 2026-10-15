"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #230 — Kth Smallest Element in a BST
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 3: Binary Search Tree (BST) Mechanics
File:           13_lc230_kth_smallest_in_bst.py

Problem Statement:
    Given the root of a binary search tree, and an integer k, return the kth
    smallest value (1-indexed) of all the values of the nodes in the tree.

Constraints:
    - The number of nodes in the tree is n.
    - 1 <= k <= n <= 10^4
    - 0 <= Node.val <= 10^4

Target Complexity:
    - Time:  O(H + k) where H is tree height.
             - O(log N + k) on balanced BSTs.
             - O(N) on worst-case degenerate trees.
    - Space: O(H) auxiliary space on explicit or call stack.
==============================================================================
"""

from collections import deque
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


def display_kth_diff(
    tree_input: list[int | None],
    k: int,
    expected_val: int,
    actual_val: int | None,
    passed: bool,
    notes: str = "",
) -> None:
    """Displays a verification summary table contrasting expected vs actual kth smallest."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input BST", style="cyan")
    table.add_column("k", style="magenta")
    table.add_column("Expected Kth", style="green")
    table.add_column("Actual Kth", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")
    table.add_column("Diagnostic Notes", style="dim")

    table.add_row(
        str(tree_input),
        str(k),
        str(expected_val),
        str(actual_val),
        status_style,
        notes,
    )
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class Solution:
    """
    Your implementation of LeetCode #230: Kth Smallest Element in a BST.

    Architectural Hints & Invariants:
        1. The Inorder Monotonicity Theorem:
           - Inorder Traversal (Left -> Node -> Right) visits nodes in strictly
             monotonically increasing order (sorted ascending).
           - Therefore, the 1st visited node is the smallest, the 2nd visited
             node is the 2nd smallest, and the k-th visited node is the answer!

        2. Early Termination (The Odometer Invariant):
           - You do NOT need to traverse or store the whole tree!
           - Decrement k each time you visit a node (pop from stack / in Node step).
           - When k reaches 0, the current node is the k-th smallest. Return immediately.

        3. Iterative Left-Spine Stack Walk:
           - Use a stack to push left children down to the smallest element.
           - Pop, decrement k, check for 0, then step curr = curr.right.
    """

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # ====================================================================
        # TODO: Implement your solution here.

        # Use an Inorder Traversal with early termination when k reaches 0.
        # ====================================================================

        ## as this seems BST we would use the in order traversal !!
        ## in which visit the left most which would be our 1st k !!
        ## then popped untill every left most is not exhausted then start right to pop if k is not readched 0

        res_val: int

        def in_order(curr: TreeNode | None):
            nonlocal k, res_val
            if not curr:
                return
            in_order(curr.left)
            # now the left most got popped decreament the k
            k -= 1
            if not k:
                # the current node is eigther left most !! curr node or right node of curr !!
                res_val = curr.val
                return

            ## this is means the current node is the k !

            ## if there is k remained process the right !!
            in_order(curr.right)

        in_order(root)
        return res_val


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule(
        "[bold cyan]LeetCode #230 — Kth Smallest Element in a BST Benchmark[/]"
    )

    test_cases = [
        {
            "name": "Case 1: Standard Balanced BST (k = 1, minimum node)",
            "tree": [3, 1, 4, None, 2],
            "k": 1,
            "expected": 1,
            "description": "Sorted order: [1, 2, 3, 4]. 1st smallest is 1.",
        },
        {
            "name": "Case 2: k in the Middle of Tree",
            "tree": [5, 3, 6, 2, 4, None, None, 1],
            "k": 3,
            "expected": 3,
            "description": "Sorted order: [1, 2, 3, 4, 5, 6]. 3rd smallest is 3.",
        },
        {
            "name": "Case 3: k = n (Maximum Element in Tree)",
            "tree": [3, 1, 4, None, 2],
            "k": 4,
            "expected": 4,
            "description": "Sorted order: [1, 2, 3, 4]. 4th smallest is 4.",
        },
        {
            "name": "Case 4: Single Node Tree",
            "tree": [10],
            "k": 1,
            "expected": 10,
            "description": "Single element tree: 1st smallest is 10.",
        },
        {
            "name": "Case 5: Skewed Degenerate BST Chain",
            "tree": [1, None, 2, None, 3, None, 4],
            "k": 3,
            "expected": 3,
            "description": "Right-skewed chain: 3rd smallest is 3.",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        root = build_tree_from_list(test["tree"])
        display_tree(root, title=f"Input BST ({test['name']})")

        actual_val = solver.kthSmallest(root, test["k"])
        passed = actual_val == test["expected"]
        if not passed:
            all_passed = False

        display_kth_diff(
            tree_input=test["tree"],
            k=test["k"],
            expected_val=test["expected"],
            actual_val=actual_val,
            passed=passed,
            notes=test["description"],
        )

    console.print("\n" + "─" * 80)
    if all_passed:
        console.print("[bold green]🎉 ALL 5 BENCHMARK TESTS PASSED SUCCESSFULLY![/]\n")
    else:
        console.print(
            "[bold red]❌ SOME BENCHMARK TESTS FAILED. Check the diagnostic panels above.[/]\n"
        )


if __name__ == "__main__":
    run_benchmark()
