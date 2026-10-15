"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #235 — Lowest Common Ancestor of a Binary Search Tree
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 3: Binary Search Tree (BST) Mechanics
File:           11_lc235_lca_of_bst.py

Problem Statement:
    Given a binary search tree (BST), find the lowest common ancestor (LCA) node
    of two given nodes in the BST.

    According to the definition of LCA on Wikipedia:
    "The lowest common ancestor is defined between two nodes p and q as the lowest
    node in T that has both p and q as descendants (where we allow a node to be a
    descendant of itself)."

Constraints:
    - The number of nodes in the tree is in the range [2, 10^5].
    - -10^9 <= Node.val <= 10^9
    - All Node.val are unique.
    - p != q
    - p and q will exist in the BST.

Target Complexity:
    - Time:  O(H) where H is the height of the BST.
             - O(log N) on a balanced binary search tree.
             - O(N) on a skewed degenerate tree.
    - Space: O(1) auxiliary space using iterative pointer walk,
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


def find_node(root: TreeNode | None, target_val: int) -> TreeNode | None:
    """Finds and returns the reference to the node with target_val in the BST."""
    curr = root
    while curr:
        if curr.val == target_val:
            return curr
        elif target_val < curr.val:
            curr = curr.left
        else:
            curr = curr.right
    return None


def format_tree_ascii(
    root: TreeNode | None,
    p_val: int | None = None,
    q_val: int | None = None,
    prefix: str = "",
    is_left: bool = True,
) -> list[str]:
    """Recursively formats a tree into an ASCII box-drawing visual representation."""
    if root is None:
        return []

    lines = []
    connector = "└── (R) " if not is_left else "├── (L) "

    tag = ""
    if root.val == p_val:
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
        format_tree_ascii(root.left, p_val, q_val, child_prefix, True)
        if root.left
        else []
    )
    right_lines = (
        format_tree_ascii(root.right, p_val, q_val, child_prefix, False)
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
    title: str = "Input Tree",
) -> None:
    """Renders the ASCII tree inside a rich panel."""
    if root is None:
        console.print(
            Panel("[dim italic]Empty Tree (None)[/]", title=title, border_style="dim")
        )
        return

    tree_lines = format_tree_ascii(root, p_val, q_val)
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
    table.add_column("Input BST", style="cyan")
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
    Your implementation of LeetCode #235: Lowest Common Ancestor of a BST.

    Architectural Hints & Invariants:
        1. The BST Ordering Property:
           - In a BST, all nodes in the left subtree are < curr.val.
           - All nodes in the right subtree are > curr.val.

        2. The River Fork Divergence Law (The Split Point):
           - At any node `curr`:
             * If BOTH p.val and q.val are STRICTLY SMALLER than curr.val:
               Both destinations lie in the left subtree -> Step Left: `curr = curr.left`.
             * If BOTH p.val and q.val are STRICTLY GREATER than curr.val:
               Both destinations lie in the right subtree -> Step Right: `curr = curr.right`.
             * Otherwise:
               p and q diverge! One is on the left, one is on the right (or one of them IS curr).
               This exact node `curr` is the LOWEST COMMON ANCESTOR! Return `curr`.

        3. Optimal Space Complexity:
           - Because you always know which single direction to step, you can implement
             this using a simple `while curr:` loop in O(1) auxiliary space!
    """

    def lowestCommonAncestor(
        self, root: TreeNode, p: TreeNode, q: TreeNode
    ) -> TreeNode:
        # ====================================================================
        # TODO: Implement your solution here.
        # Use the Iterative Pointer Walk to locate the River Fork split point.
        # ====================================================================
        """
        strategy :-
            LCA least common ancestor so the actual node which is the ancestor
            of (p,q) is which node satisfy this **pre** order condtion !!
            compare (p,q) < curr.val : the ancestor is in the left sub tree
            compare (p,q) > curr.val : the ancestor is in the righ sub tree

            and if p<curr.val<q or q<curr.val<p so ancestor is curr node !!
            because of BST time is o(n.logn)
        """

        lca: TreeNode

        def pre_order(curr: TreeNode | None) -> TreeNode | None:
            if not curr:
                return
            ## left sub tree
            if all((p.val < curr.val, q.val < curr.val)):
                return pre_order(curr.left)

            # right sub tree
            if all((p.val > curr.val, q.val > curr.val)):
                return pre_order(curr.right)

            # result node if so !!
            nonlocal lca
            lca = curr

        _ = pre_order(root)
        return lca


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule(
        "[bold cyan]LeetCode #235 — Lowest Common Ancestor of a BST Benchmark[/]"
    )

    test_cases = [
        {
            "name": "Case 1: Standard Split Point at Root",
            "tree": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5],
            "p": 2,
            "q": 8,
            "expected": 6,
            "description": "p=2 is on the left, q=8 is on the right. Root 6 is the split point.",
        },
        {
            "name": "Case 2: Self-Ancestor (Direct Parent as LCA)",
            "tree": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5],
            "p": 2,
            "q": 4,
            "expected": 2,
            "description": "Both p and q are in left subtree of 6. At node 2, p=2 is the parent of q=4. LCA is 2.",
        },
        {
            "name": "Case 3: Split Point Deep in Subtree",
            "tree": [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5],
            "p": 3,
            "q": 5,
            "expected": 4,
            "description": "Both 3, 5 < 6 (step left to 2). Both 3, 5 > 2 (step right to 4). At 4: 3 < 4 < 5 (split point is 4).",
        },
        {
            "name": "Case 4: Minimal Two-Node Tree",
            "tree": [2, 1],
            "p": 2,
            "q": 1,
            "expected": 2,
            "description": "Root 2 has left child 1. Node 2 is the LCA.",
        },
        {
            "name": "Case 5: Skewed Degenerate BST Chain",
            "tree": [1, None, 2, None, 3, None, 4],
            "p": 2,
            "q": 4,
            "expected": 2,
            "description": "Both 2, 4 > 1 (step right to 2). At 2, p=2 matches, so 2 is the LCA.",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        root = build_tree_from_list(test["tree"])
        p_node = find_node(root, test["p"])
        q_node = find_node(root, test["q"])

        display_tree(
            root, p_val=test["p"], q_val=test["q"], title=f"Input BST ({test['name']})"
        )

        actual_node = solver.lowestCommonAncestor(root, p_node, q_node)
        actual_val = actual_node.val if actual_node else None
        passed = actual_val == test["expected"]
        if not passed:
            all_passed = False

        display_lca_diff(
            tree_input=test["tree"],
            p_val=test["p"],
            q_val=test["q"],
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
