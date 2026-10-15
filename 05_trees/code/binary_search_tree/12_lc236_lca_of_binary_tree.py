"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #236 — Lowest Common Ancestor of a Binary Tree
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 3: Binary Search Tree (BST) Mechanics / Tree Convergence
File:           12_lc236_lca_of_binary_tree.py

Problem Statement:
    Given a binary tree, find the lowest common ancestor (LCA) of two given
    nodes in the tree: p and q.

    According to the definition of LCA on Wikipedia:
    "The lowest common ancestor is defined between two nodes p and q as the lowest
    node in T that has both p and q as descendants (where we allow a node to be a
    descendant of itself)."

Key Distinctions vs LC #235 (BST LCA):
    - In LC #235, the tree was a Binary Search Tree (ordered: L < Root < R).
      We compared node values to prune branches in O(H) time and O(1) space.
    - Here in LC #236, the tree is a GENERAL UNORDERED Binary Tree!
      You CANNOT use value comparisons (< or >) to determine which subtree
      contains p or q. You must search recursively using divide-and-conquer.

Constraints:
    - The number of nodes in the tree is in the range [2, 10^5].
    - -10^9 <= Node.val <= 10^9
    - All Node.val are unique.
    - p != q
    - p and q will exist in the tree.

Target Complexity:
    - Time:  O(N) where N is the number of nodes in the tree.
             (In the worst case, we must visit every node to find p and q).
    - Space: O(H) where H is the height of the tree.
             - O(log N) on a balanced tree.
             - O(N) on a skewed degenerate tree.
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
    total = len(values)

    while queue and idx < total:
        curr = queue.popleft()

        # Left child
        if idx < total and values[idx] is not None:
            curr.left = TreeNode(values[idx])  # type: ignore[arg-type]
            queue.append(curr.left)
        idx += 1

        # Right child
        if idx < total and values[idx] is not None:
            curr.right = TreeNode(values[idx])  # type: ignore[arg-type]
            queue.append(curr.right)
        idx += 1

    return root


def find_node(root: TreeNode | None, val: int) -> TreeNode | None:
    """Finds and returns the node reference with the specified value using BFS."""
    if not root:
        return None
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.val == val:
            return node
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return None


def format_tree_ascii(
    root: TreeNode | None,
    p_val: int | None = None,
    q_val: int | None = None,
    lca_val: int | None = None,
    prefix: str = "",
    is_left: bool = True,
) -> list[str]:
    """Generates ASCII tree lines with syntax highlighting for p, q, and LCA."""
    if not root:
        return []

    lines: list[str] = []
    connector = "├── (L) " if is_left else "└── (R) "

    tag = ""
    if root.val == lca_val:
        tag = " [bold green underline](LCA ★)[/]"
    elif root.val == p_val:
        tag = " [bold red](p)[/]"
    elif root.val == q_val:
        tag = " [bold magenta](q)[/]"

    if not prefix:
        lines.append(f"[bold cyan]Root:[/] [bold yellow][{root.val}][/]{tag}")
    else:
        branch = f"[dim]{prefix}{connector}[/]"
        lines.append(f"{branch}[bold yellow][{root.val}][/]{tag}")

    child_prefix = prefix + ("    " if not is_left else "│   ")
    left_lines = (
        format_tree_ascii(root.left, p_val, q_val, lca_val, child_prefix, True)
        if root.left
        else []
    )
    right_lines = (
        format_tree_ascii(root.right, p_val, q_val, lca_val, child_prefix, False)
        if root.right
        else []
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


def display_tree(
    root: TreeNode | None,
    p_val: int | None = None,
    q_val: int | None = None,
    lca_val: int | None = None,
    title: str = "Binary Tree Structure",
) -> None:
    """Prints a styled Rich Panel containing the ASCII representation of the tree."""
    if not root:
        console.print(
            Panel("[dim italic]Empty Tree[/]", title=title, border_style="dim")
        )
        return

    tree_lines = format_tree_ascii(root, p_val, q_val, lca_val)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


def display_lca_diff(
    tree_input: list[int | None],
    p_val: int,
    q_val: int,
    expected_val: int,
    actual_val: int | None,
    passed: bool,
    notes: str = "",
) -> None:
    """Displays a verification summary table contrasting expected vs actual LCA."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input Tree", style="cyan")
    table.add_column("Targets (p, q)", style="magenta")
    table.add_column("Expected LCA", style="green")
    table.add_column("Actual LCA", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")
    table.add_column("Diagnostic Notes", style="dim")

    table.add_row(
        str(tree_input),
        f"p={p_val}, q={q_val}",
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
    Your implementation of LeetCode #236: Lowest Common Ancestor of a Binary Tree.

    Architectural Hints & Invariants:
        1. The Unordered Reality:
           - You cannot use BST value comparisons (< or >).
           - You must use Bottom-Up Divide & Conquer (Postorder traversal).

        2. The Base Case (Target Detection):
           - If root is None, return None.
           - If root is p OR root is q, return root!
             (If a node IS p or q, it immediately bubbles itself up to its parent).

        3. Subtree Delegation (Divide):
           - Recursively search the left subtree: `left = self.lowestCommonAncestor(root.left, p, q)`
           - Recursively search the right subtree: `right = self.lowestCommonAncestor(root.right, p, q)`

        4. Bubbling & Convergence (Conquer / Combine):
           - Case A (Convergence / Split Point):
             Both `left` and `right` returned non-None!
             One target was found in the left subtree, and the other in the right subtree.
             Therefore, `root` is the direct Lowest Common Ancestor! Return `root`.
           - Case B (One-Sided Bubble):
             Only one side returned non-None (e.g. `left` is non-None, `right` is None).
             Bubble up whichever side returned a valid node (`return left if left else right`).
           - Case C (Neither found):
             Both sides returned None. Return None.
    """

    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode | None:
        """Finds the lowest common ancestor node of two given nodes p and q."""

        ## strategy because the tree is un sorted binary tree we have to go through each
        ## branch until we dont found (p and q)
        ## this is :- post order divide and conquer method !! left -> right -> node
        ## try to find the (p or q) in left then if
        ## found None or (p or q) return immediately
        ## then try to found it on right branch of (p or q)

        ## if both branch return something it means the curr node is the apex point !

        def post_order(
            curr: TreeNode | None, p: TreeNode, q: TreeNode
        ) -> TreeNode | None:
            if not curr:
                return
            if any((p.val == curr.val, q.val == curr.val)):
                return curr
            left = post_order(curr.left, p, q)
            right = post_order(curr.right, p, q)

            if all((left, right)):
                # this means current is the apex
                return curr

            if left:
                # that means we got (p or q) in left but, not in right
                # so the another target (q) could be further down of (p)
                # in that case the apex is left
                return left

            if right:
                # that means we got (p or q) in right but, not in left
                # so the another target (q) could be further down of (p)
                # in that case the apex is right
                return right

        return post_order(root, p, q)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark_suite() -> None:
    """Executes the test suite with interactive Rich visual output and diagnostics."""
    test_cases: list[dict] = [
        {
            "id": "Test Case 1",
            "desc": "Standard divergence across opposite subtrees (p in left, q in right)",
            "tree": [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4],
            "p": 5,
            "q": 1,
            "expected": 3,
            "notes": "p=5 is in left subtree, q=1 is in right subtree. Root 3 is the LCA.",
        },
        {
            "id": "Test Case 2",
            "desc": "Direct ancestor relationship (p is ancestor of q)",
            "tree": [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4],
            "p": 5,
            "q": 4,
            "expected": 5,
            "notes": "Node 5 is the ancestor of node 4. By definition, 5 is descendant of itself.",
        },
        {
            "id": "Test Case 3",
            "desc": "Minimal two-node tree (root and left child)",
            "tree": [1, 2],
            "p": 1,
            "q": 2,
            "expected": 1,
            "notes": "Minimal boundary: root is 1, child is 2. LCA is 1.",
        },
        {
            "id": "Test Case 4",
            "desc": "Deep leaf nodes under the same local subtree",
            "tree": [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4],
            "p": 7,
            "q": 4,
            "expected": 2,
            "notes": "Both nodes 7 and 4 are children of node 2. Local LCA is 2.",
        },
        {
            "id": "Test Case 5",
            "desc": "Deep left leaf and root node",
            "tree": [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4],
            "p": 6,
            "q": 3,
            "expected": 3,
            "notes": "One node is root 3, the other is deep leaf 6. LCA is root 3.",
        },
    ]

    console.print(
        "\n[bold cyan]========================================================[/]"
    )
    console.print(
        "[bold yellow]🚀 LEETCODE #236 — LOWEST COMMON ANCESTOR OF A BINARY TREE[/]"
    )
    console.print(
        "[bold cyan]========================================================[/]\n"
    )

    solution = Solution()
    passed_count = 0

    for test in test_cases:
        console.print(f"[bold blue]▶ Running {test['id']}:[/] [white]{test['desc']}[/]")

        root = build_tree_from_list(test["tree"])
        p_node = find_node(root, test["p"])
        q_node = find_node(root, test["q"])

        assert root is not None, "Root must not be None"
        assert p_node is not None, f"Node {test['p']} not found in tree"
        assert q_node is not None, f"Node {test['q']} not found in tree"

        display_tree(
            root, test["p"], test["q"], test["expected"], title=f"Input: {test['id']}"
        )

        actual_node = solution.lowestCommonAncestor(root, p_node, q_node)
        actual_val = actual_node.val if actual_node else None
        passed = actual_val == test["expected"]

        if passed:
            passed_count += 1

        display_lca_diff(
            tree_input=test["tree"],
            p_val=test["p"],
            q_val=test["q"],
            expected_val=test["expected"],
            actual_val=actual_val,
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
