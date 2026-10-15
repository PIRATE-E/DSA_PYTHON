"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #105 — Construct Binary Tree from Preorder and Inorder Traversal
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 4: Tree Construction & Serialization
File:           14_lc105_build_tree_preorder_inorder.py

Problem Statement:
    Given two integer arrays preorder and inorder where preorder is the preorder
    traversal of a binary tree and inorder is the inorder traversal of the same
    tree, construct and return the binary tree.

Key Invariant & Architectural Archetype:
    1. Preorder Traversal is [Root -> Left -> Right]:
       - The very first element in `preorder` is ALWAYS the root of the current subtree.
    2. Inorder Traversal is [Left -> Root -> Right]:
       - Locating the root's value inside `inorder` acts as a knife!
       - Everything to the left of the root in `inorder` belongs to the LEFT subtree.
       - Everything to the right of the root in `inorder` belongs to the RIGHT subtree.
    3. Hash Map Optimization:
       - Searching for the root value inside `inorder` with `inorder.index(...)` takes O(N)
         time per node, causing overall O(N^2) quadratic time.
       - Building an upfront value-to-index mapping (`{val: idx}`) reduces root lookup
         to O(1) constant time, achieving optimal O(N) linear time!
    4. Two-Pointer Windowing vs List Slicing:
       - Python list slicing (`preorder[1:mid]`) creates fresh sub-lists in memory (O(N) copy).
       - Passing integer window boundaries (`in_left`, `in_right`) achieves O(1) auxiliary
         space per frame (total O(H) call stack).

Constraints:
    - 1 <= preorder.length <= 3000
    - inorder.length == preorder.length
    - -3000 <= preorder[i], inorder[i] <= 3000
    - preorder and inorder consist of unique values.
    - Each value of inorder also appears in preorder.
    - preorder is guaranteed to be the preorder traversal of the tree.
    - inorder is guaranteed to be the inorder traversal of the tree.

Target Complexity:
    - Time:  O(N) linear time using an upfront hash map for O(1) inorder lookups.
    - Space: O(N) space for the hash map + O(H) recursive call stack frames.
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
def tree_to_level_order_list(root: TreeNode | None) -> list[int | None]:
    """Converts a binary tree into a LeetCode-style level-order list (with trailing Nones trimmed)."""
    if not root:
        return []

    result: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Trim trailing Nones
    while result and result[-1] is None:
        result.pop()

    return result


def format_tree_ascii(
    root: TreeNode | None,
    prefix: str = "",
    is_left: bool = True,
) -> list[str]:
    """Generates visual ASCII tree lines for console display."""
    if not root:
        return []

    lines: list[str] = []
    connector = "├── (L) " if is_left else "└── (R) "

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


def display_tree(root: TreeNode | None, title: str = "Constructed Binary Tree") -> None:
    """Displays the tree inside a styled Rich panel."""
    if not root:
        console.print(
            Panel("[dim italic]Empty Tree[/]", title=title, border_style="dim")
        )
        return

    tree_lines = format_tree_ascii(root)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


def display_construction_diff(
    preorder: list[int],
    inorder: list[int],
    expected_list: list[int | None],
    actual_list: list[int | None],
    passed: bool,
    notes: str = "",
) -> None:
    """Displays a verification summary table contrasting expected vs actual constructed tree."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Preorder Traversal", style="cyan")
    table.add_column("Inorder Traversal", style="magenta")
    table.add_column("Expected Tree (Level-Order)", style="green")
    table.add_column("Actual Tree (Level-Order)", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")
    table.add_column("Diagnostic Notes", style="dim")

    table.add_row(
        str(preorder),
        str(inorder),
        str(expected_list),
        str(actual_list),
        status_style,
        notes,
    )
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class Solution:
    """
    Your implementation of LeetCode #105: Construct Binary Tree from Preorder and Inorder.

    Architectural Hints & Invariants:
        1. Preorder Root Order:
           - Preorder visits: Root -> Left -> Right.
           - We can maintain a moving index `pre_idx = 0` (or advance it per recursive call).
           - Every call consumes `root_val = preorder[pre_idx]`, increments `pre_idx`,
             and instantiates `root = TreeNode(root_val)`.

        2. Inorder Boundary Partitioning (The Slicing Knife):
           - Inorder visits: Left -> Root -> Right.
           - Locate `root_val` inside `inorder` at position `mid`.
           - Everything from `in_left` to `mid - 1` forms the LEFT subtree.
           - Everything from `mid + 1` to `in_right` forms the RIGHT subtree.

        3. Order of Construction:
           - Because `preorder` explores Left before Right, you MUST construct `root.left`
             BEFORE constructing `root.right`!
             root.left = helper(in_left, mid - 1)
             root.right = helper(mid + 1, in_right)

        4. Base Case:
           - If `in_left > in_right`, the current subtree has no nodes left. Return `None`.
    """

    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """Constructs a binary tree from preorder and inorder traversal arrays."""

        inorder_dict = {val: inx for inx, val in enumerate(inorder)}

        print(
            f"inorder dict : {inorder_dict} \ninorder list : {inorder}\npreorder list : {preorder}"
        )
        root_val_pre_ord_ls: int = preorder[0]
        root_inx_pre_ord_ls: int = 0

        def recur_construct(in_start: int, in_end: int) -> TreeNode | None:
            nonlocal root_inx_pre_ord_ls
            if in_start > in_end:
                return None

            root_val = preorder[root_inx_pre_ord_ls]
            root_inx_pre_ord_ls += 1
            root_node = TreeNode(val=root_val)

            mid_idx = inorder_dict[root_val]

            # from current mid_idx which is inx of value of current preorder element in the inorder dict !!
            # so the boundaries are from left most to just immediate child !!
            # boundaries would be eventually hit on the leaf when for left (0 > 0-1) right ((n-1) > (n-1) + 1) because
            # the leaf would always be for left is 0 and right is n-1
            root_node.left = recur_construct(in_start, mid_idx - 1)
            root_node.right = recur_construct(mid_idx + 1, in_end)

            return root_node

        # in_start and in_end doesnt means the current node would be created according them they
        # are just ranges would be eventually gonna hit when we reached for left leaf or rigt leaf
        return recur_construct(0, len(inorder) - 1)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark_suite() -> None:
    """Executes the test suite with interactive Rich visual output and diagnostics."""
    test_cases: list[dict] = [
        {
            "id": "Test Case 1",
            "desc": "Standard balanced tree with left and right subtrees",
            "preorder": [3, 9, 20, 15, 7],
            "inorder": [9, 3, 15, 20, 7],
            "expected": [3, 9, 20, None, None, 15, 7],
            "notes": "Root 3 splits inorder into [9] (left) and [15, 20, 7] (right).",
        },
        {
            "id": "Test Case 2",
            "desc": "Single-node boundary tree",
            "preorder": [-1],
            "inorder": [-1],
            "expected": [-1],
            "notes": "Minimal boundary: single root node with no children.",
        },
        {
            "id": "Test Case 3",
            "desc": "Left-skewed linear tree",
            "preorder": [1, 2, 3],
            "inorder": [3, 2, 1],
            "expected": [1, 2, None, 3],
            "notes": "Every node only has a left child. Inorder is reverse of preorder.",
        },
        {
            "id": "Test Case 4",
            "desc": "Right-skewed linear tree",
            "preorder": [1, 2, 3],
            "inorder": [1, 2, 3],
            "expected": [1, None, 2, None, 3],
            "notes": "Every node only has a right child. Inorder matches preorder exactly.",
        },
        {
            "id": "Test Case 5",
            "desc": "Asymmetric multi-level tree",
            "preorder": [1, 2, 4, 5, 3],
            "inorder": [4, 2, 5, 1, 3],
            "expected": [1, 2, 3, 4, 5],
            "notes": "Node 1 is root; Node 2 has children 4 and 5; Node 3 is right leaf.",
        },
    ]

    console.print(
        "\n[bold cyan]========================================================[/]"
    )
    console.print(
        "[bold yellow]🚀 LEETCODE #105 — CONSTRUCT TREE FROM PREORDER & INORDER[/]"
    )
    console.print(
        "[bold cyan]========================================================[/]\n"
    )

    solution = Solution()
    passed_count = 0

    for test in test_cases:
        console.print(f"[bold blue]▶ Running {test['id']}:[/] [white]{test['desc']}[/]")

        constructed_root = solution.buildTree(test["preorder"], test["inorder"])
        actual_list = tree_to_level_order_list(constructed_root)
        passed = actual_list == test["expected"]

        if passed:
            passed_count += 1

        display_tree(constructed_root, title=f"Output: {test['id']}")

        display_construction_diff(
            preorder=test["preorder"],
            inorder=test["inorder"],
            expected_list=test["expected"],
            actual_list=actual_list,
            passed=passed,
            notes=test["notes"],
        )
        console.print()

    summary_color = "green" if passed_count == len(test_cases) else "red"
    console.print(
        Panel(
            f"[bold {summary_color}]Benchmark Summary: {passed_count}/{len(test_cases)} tests passed.[/]",
            border_style=summary_color,
        )
    )


if __name__ == "__main__":
    run_benchmark_suite()
