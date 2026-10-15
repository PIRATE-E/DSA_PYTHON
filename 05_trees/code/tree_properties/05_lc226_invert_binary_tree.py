"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #226 — Invert Binary Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 2: Structural Properties
File:           05_lc226_invert_binary_tree.py

Problem Statement:
    Given the root of a binary tree, invert the tree, and return its root.
    Inverting a binary tree means swapping the left and right subtrees of every
    node in the tree (creating its mirror reflection).

Constraints:
    - The number of nodes in the tree is in the range [0, 100].
    - -100 <= Node.val <= 100

Target Complexity:
    - Time:  O(N) where N is the total number of nodes (each node visited once).
    - Space: O(H) where H is tree height for the recursion stack (O(N) worst case).
==============================================================================
"""

from collections import deque
from collections.abc import Generator
from operator import le
from typing import Any, Optional
from rich.console import Console
from rich.panel import Panel
from rich.markup import escape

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


def tree_to_level_order(root: TreeNode | None) -> list[int | None]:
    """Serializes a binary tree into a trimmed level-order list for comparison."""
    if not root:
        return []

    result: list[int | None] = []
    queue: deque[TreeNode | None] = deque([root])

    while queue:
        curr = queue.popleft()
        if curr:
            result.append(curr.val)
            queue.append(curr.left)
            queue.append(curr.right)
        else:
            result.append(None)

    # Trim trailing Nones to match canonical representation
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


def visualize_tree(root: TreeNode | None, title: str = "Binary Tree Topology"):
    """Displays a rich diagnostic panel showing the tree hierarchy."""
    if not root:
        console.print(
            Panel(
                "[dim italic]Empty Tree (None)[/dim italic]",
                title=title,
                border_style="cyan",
            )
        )
        return

    tree_lines = format_tree_ascii(root)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class Solution:
    """
    Your implementation of LeetCode #226: Invert Binary Tree.

    Architectural Hints:
        - Base Case: What if root is None?
        - Pointer Inversion:
            How do you swap the left and right pointers in Python in a single line?
            `root.left, root.right = ...`
        - Recursive Step:
            After (or before) swapping the pointers at the current node, what must
            you do to the left and right subtrees?
    """

    def _swap_childs(self, parent: TreeNode | None):
        """
        PARADIGM 1: Bottom-Up Postorder Tree Inversion (User Implementation).
        Recursively inverts the left and right subtrees first, then wires the
        inverted results to opposite sides before bubbling the parent upward.
        """
        if not parent:
            return None

        left = self._swap_childs(parent.left)
        right = self._swap_childs(parent.right)

        parent.left = right
        parent.right = left

        return parent

    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        """Primary solution entry point using Bottom-Up Postorder."""
        return self._swap_childs(root)

    def invertTree_preorder(self, root: TreeNode | None) -> TreeNode | None:
        """
        PARADIGM 2: Top-Down Preorder with Python Atomic Tuple Swap.
        Swaps pointers at current node on entry, then inverts child branches.
        """
        if not root:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree_preorder(root.left)
        self.invertTree_preorder(root.right)
        return root

    def invertTree_iterative_bfs(self, root: TreeNode | None) -> TreeNode | None:
        """
        PARADIGM 3: BFS Level-Order Queue Inversion.
        Traverses tree level-by-level, swapping left and right children at every node.
        """
        if not root:
            return None
        queue = deque([root])
        while queue:
            curr = queue.popleft()
            curr.left, curr.right = curr.right, curr.left
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        return root

    def invertTree_iterative_stack(self, root: TreeNode | None) -> TreeNode | None:
        """
        PARADIGM 4: Manual Explicit LIFO Stack (Heap Stack).
        DFS traversal without OS call-stack overhead.
        """
        if not root:
            return None
        stack = [root]
        while stack:
            curr = stack.pop()
            curr.left, curr.right = curr.right, curr.left
            if curr.left:
                stack.append(curr.left)
            if curr.right:
                stack.append(curr.right)
        return root


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #226: INVERT BINARY TREE — TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing pointer inversion on full, asymmetric, and boundary trees[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4
    solution = Solution()

    # -------------------------------------------------------------------------
    # Test Suite 1: Full Symmetric Tree [4, 2, 7, 1, 3, 6, 9]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Full Tree [4, 2, 7, 1, 3, 6, 9] ═══[/bold yellow]"
    )
    try:
        raw_list1 = [4, 2, 7, 1, 3, 6, 9]
        tree1 = build_tree_from_list(raw_list1)
        expected1 = [4, 7, 2, 9, 6, 3, 1]

        visualize_tree(tree1, title="Before Inversion")
        inverted1 = solution.invertTree(tree1)
        got1 = tree_to_level_order(inverted1)
        visualize_tree(inverted1, title="After Inversion")

        if got1 == expected1:
            console.print(
                f"[bold green]✔ TEST 1 PASSED:[/] Got {got1} == Expected {expected1}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n"
                    f"Expected: {expected1}\n"
                    f"Got:      {got1}",
                    title="Inversion Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Small Asymmetric Tree [2, 1, 3]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Small Tree [2, 1, 3] ═══[/bold yellow]"
    )
    try:
        raw_list2 = [2, 1, 3]
        tree2 = build_tree_from_list(raw_list2)
        expected2 = [2, 3, 1]

        inverted2 = solution.invertTree(tree2)
        got2 = tree_to_level_order(inverted2)

        if got2 == expected2:
            console.print(
                f"[bold green]✔ TEST 2 PASSED:[/] Got {got2} == Expected {expected2}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED![/bold red]\n"
                    f"Expected: {expected2}\n"
                    f"Got:      {got2}",
                    title="Small Tree Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 2 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 3: Boundary Trees (Empty Tree & Single Node)
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Boundary Trees (Empty & Single Node) ═══[/bold yellow]"
    )
    try:
        tree_empty = build_tree_from_list([])
        tree_single = build_tree_from_list([42])

        got_empty = tree_to_level_order(solution.invertTree(tree_empty))
        got_single = tree_to_level_order(solution.invertTree(tree_single))

        t3_failures = []
        if got_empty != []:
            t3_failures.append(f"Empty tree expected [], got {got_empty}")
        if got_single != [42]:
            t3_failures.append(f"Single node tree expected [42], got {got_single}")

        if not t3_failures:
            console.print(
                "[bold green]✔ TEST 3 PASSED:[/] Base cases handled cleanly (Empty: [], Single: [42])!"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 3 FAILED![/bold red]\n" + "\n".join(t3_failures),
                    title="Boundary Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 3 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 4: One-Sided Chain [1, 2, None, 3]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: One-Sided Left Chain [1, 2, None, 3] ═══[/bold yellow]"
    )
    try:
        raw_list4 = [1, 2, None, 3]
        tree4 = build_tree_from_list(raw_list4)
        expected4 = [1, None, 2, None, 3]

        inverted4 = solution.invertTree(tree4)
        got4 = tree_to_level_order(inverted4)

        if got4 == expected4:
            console.print(
                f"[bold green]✔ TEST 4 PASSED:[/] Left-chain inverted into right-chain: {got4}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 4 FAILED![/bold red]\n"
                    f"Expected: {expected4}\n"
                    f"Got:      {got4}",
                    title="One-Sided Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 4 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Final Score
    # -------------------------------------------------------------------------
    score_style = "bold green" if passed_count == total_count else "bold red"
    console.print(
        Panel.fit(
            f"[{score_style}]FINAL BENCHMARK SCORE: {passed_count} / {total_count} SUITES PASSED[/{score_style}]",
            border_style="green" if passed_count == total_count else "red",
        )
    )


if __name__ == "__main__":
    run_all_tests()
