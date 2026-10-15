"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #700 — Search in a Binary Search Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 3: Binary Search Tree (BST) Mechanics
File:           09_lc700_search_in_bst.py

Problem Statement:
    You are given the root of a binary search tree (BST) and an integer val.
    Find the node in the BST that the node's value equals val and return the
    subtree rooted with that node. If such a node does not exist, return null.

Constraints:
    - The number of nodes in the tree is in the range [1, 5000].
    - 1 <= Node.val <= 10^7
    - root is a binary search tree.
    - 1 <= val <= 10^7

Target Complexity:
    - Time:  O(H) where H is the height of the BST.
             - O(log N) average/balanced tree.
             - O(N) worst-case skewed tree.
    - Space: O(1) auxiliary space using iterative pointer traversal,
             or O(H) call stack frames if using recursion.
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


def serialize_tree_level_order(root: TreeNode | None) -> list[int | None]:
    """Serializes a subtree back into a trimmed level-order list for comparison."""
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        curr = queue.popleft()
        if curr is not None:
            result.append(curr.val)
            queue.append(curr.left)
            queue.append(curr.right)
        else:
            result.append(None)

    # Trim trailing None values
    while result and result[-1] is None:
        result.pop()

    return result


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


def display_search_diff(
    tree_input: list[int | None],
    target_val: int,
    expected: list[int | None],
    actual: list[int | None],
    passed: bool,
) -> None:
    """Displays a failure or success summary table contrasting expected vs actual."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input BST", style="cyan")
    table.add_column("Target Val", style="magenta")
    table.add_column("Expected Subtree", style="green")
    table.add_column("Actual Subtree", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")

    table.add_row(
        str(tree_input),
        str(target_val),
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
    Your implementation of LeetCode #700: Search in a Binary Search Tree.

    Architectural Hints & Invariants:
        1. The BST Ordering Property:
           - For ANY node:
             * Every node in left subtree has `val < node.val`.
             * Every node in right subtree has `val > node.val`.

        2. Branch Elimination (Binary Search on a Tree):
           - If `curr` is None: We reached a leaf dead-end; target does not exist -> return None.
           - If `curr.val == val`: Target located! Return `curr`.
           - If `val < curr.val`: Target can ONLY exist in left subtree; discard right branch completely.
           - If `val > curr.val`: Target can ONLY exist in right subtree; discard left branch completely.

        3. Two Paradigms:
           - Paradigm A (Iterative): Use a `while curr:` loop with zero call stack overhead (O(1) space).
           - Paradigm B (Recursive): Self-similar recursive return `return self.searchBST(curr.left/right, val)`.
    """

    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # ====================================================================
        # TODO: Implement your solution here.
        # ====================================================================
        curr = root
        result: TreeNode | None = None

        while curr:
            if val == curr.val:
                result = curr
                break
            elif val < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule(
        "[bold cyan]LeetCode #700 — Search in a Binary Search Tree Benchmark[/]"
    )

    test_cases = [
        {
            "name": "Case 1: Target Exists in Left Subtree",
            "input": [4, 2, 7, 1, 3],
            "val": 2,
            "expected": [2, 1, 3],
            "description": "Target 2 is root of left subtree; returns subtree rooted at 2.",
        },
        {
            "name": "Case 2: Target Does Not Exist",
            "input": [4, 2, 7, 1, 3],
            "val": 5,
            "expected": [],
            "description": "5 > 4 (goes right to 7), 5 < 7 (goes left to None). Returns None (empty list).",
        },
        {
            "name": "Case 3: Target Is Global Root",
            "input": [4, 2, 7, 1, 3],
            "val": 4,
            "expected": [4, 2, 7, 1, 3],
            "description": "Target is the root itself; returns the entire tree unchanged.",
        },
        {
            "name": "Case 4: Target Is a Deep Leaf Node",
            "input": [4, 2, 7, 1, 3],
            "val": 3,
            "expected": [3],
            "description": "Target 3 is a leaf with no children; returns single node [3].",
        },
        {
            "name": "Case 5: Skewed Degenerate BST Chain",
            "input": [1, None, 2, None, 3, None, 4],
            "val": 3,
            "expected": [3, None, 4],
            "description": "Right-skewed chain; steps down 1 -> 2 -> 3; returns subtree [3, None, 4].",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        tree = build_tree_from_list(test["input"])
        display_tree(tree, title=f"Input BST (Case {i})")

        actual_node = solver.searchBST(tree, test["val"])
        actual_serialized = serialize_tree_level_order(actual_node)
        passed = actual_serialized == test["expected"]

        if not passed:
            all_passed = False

        display_search_diff(
            tree_input=test["input"],
            target_val=test["val"],
            expected=test["expected"],
            actual=actual_serialized,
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
