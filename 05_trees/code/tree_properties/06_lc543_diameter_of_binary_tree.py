"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #543 — Diameter of Binary Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 2: Structural Properties
File:           06_lc543_diameter_of_binary_tree.py

Problem Statement:
    Given the root of a binary tree, return the length of the diameter of the tree.
    The diameter of a binary tree is the length of the longest path between any
    two nodes in a tree. This path may or may not pass through the root.
    The length of a path between two nodes is represented by the number of edges
    between them.

Constraints:
    - The number of nodes in the tree is in the range [1, 10^4].
    - -100 <= Node.val <= 100

Target Complexity:
    - Time:  O(N) where N is the total number of nodes (every node visited once).
    - Space: O(H) where H is tree height for the recursion stack (O(log N) balanced, O(N) skewed).
==============================================================================
"""

from collections import deque
from operator import le
from typing import Optional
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
    Your implementation of LeetCode #543: Diameter of Binary Tree.

    Architectural Hints & Invariants:
        - What is Diameter?
            The number of EDGES along the longest path between any two nodes.
            Number of edges = (number of nodes on path) - 1.
        - The Dual Responsibility Pattern:
            A single recursive helper function does two distinct tasks:
            1. Return Value to Caller:
               Returns the HEIGHT of the current node (1 + max(left_h, right_h)).
            2. Side-Effect Tracker (Global/Nonlocal Max):
               At the current node as an apex turning point, the longest path
               through this node is `left_h + right_h`.
               Update `max_diameter = max(max_diameter, left_h + right_h)`.
        - Base Case:
            What is the height of None? (0).
    """

    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        """
        Calculates the diameter of a binary tree (longest path in edges between any two nodes).

        Complexity:
            - Time Complexity: O(N) where N is the number of nodes (visits each node exactly once).
            - Space Complexity: O(H) where H is tree height for the recursion call stack
              (O(log N) for balanced trees, O(N) for degenerate skewed trees).

        Dual Responsibility Invariant:
            - Local Diameter (Bridge): left_depth + right_depth updates `running_max`.
            - Subtree Height (Stick): 1 + max(left_depth, right_depth) returned to parent caller.
        """
        running_max = 0

        def diameter_recur(r_node: TreeNode | None) -> int:
            nonlocal running_max
            # Base Case: Empty subtree contributes 0 depth/height
            if not r_node:
                return 0

            # Bottom-Up Postorder Traversal: Measure both child branches first
            left_depth = diameter_recur(r_node.left)
            right_depth = diameter_recur(r_node.right)

            # Contract 2 (Local Bridge): Sum left and right branches at current apex summit
            apex_point_total_edges = left_depth + right_depth
            running_max = max(running_max, apex_point_total_edges)

            # Contract 1 (Height to Caller): Report single deepest branch + 1 for current node
            deepest_branch = max(left_depth, right_depth)
            return 1 + deepest_branch

        # Launch the bottom-up traversal (updates running_max via side effect)
        diameter_recur(root)

        # Return the accumulated global diameter
        return running_max


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #543: DIAMETER OF BINARY TREE — TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing dual responsibility tracking on canonical, boundary, and off-root trees[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4
    solution = Solution()

    # -------------------------------------------------------------------------
    # Test Suite 1: Canonical LeetCode Tree [1, 2, 3, 4, 5]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Canonical Tree [1, 2, 3, 4, 5] ═══[/bold yellow]"
    )
    try:
        raw_list1 = [1, 2, 3, 4, 5]
        tree1 = build_tree_from_list(raw_list1)
        expected1 = 3  # Path [4, 2, 1, 3] or [5, 2, 1, 3] -> 3 edges

        visualize_tree(tree1, title="Test 1 Tree Structure")
        got1 = solution.diameterOfBinaryTree(tree1)

        if got1 == expected1:
            console.print(
                f"[bold green]✔ TEST 1 PASSED:[/] Got {got1} == Expected {expected1} edges"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n"
                    f"Expected: {expected1} edges\n"
                    f"Got:      {got1}",
                    title="Canonical Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Two-Node Minimal Branch [1, 2]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Two-Node Minimal Branch [1, 2] ═══[/bold yellow]"
    )
    try:
        raw_list2 = [1, 2]
        tree2 = build_tree_from_list(raw_list2)
        expected2 = 1  # 1 edge between node 1 and node 2

        visualize_tree(tree2, title="Test 2 Two-Node Tree")
        got2 = solution.diameterOfBinaryTree(tree2)

        if got2 == expected2:
            console.print(
                f"[bold green]✔ TEST 2 PASSED:[/] Got {got2} == Expected {expected2} edge"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED![/bold red]\n"
                    f"Expected: {expected2}\n"
                    f"Got:      {got2}",
                    title="Two-Node Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 2 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 3: Boundary Trees (Empty & Single Node)
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Boundary Trees (Single Node [42]) ═══[/bold yellow]"
    )
    try:
        tree_single = build_tree_from_list([42])
        got_single = solution.diameterOfBinaryTree(tree_single)

        if got_single == 0:
            console.print(
                "[bold green]✔ TEST 3 PASSED:[/] Single node correctly has 0 edges diameter!"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 3 FAILED![/bold red]\n"
                    f"Single node tree expected 0 edges, got {got_single}",
                    title="Boundary Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 3 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 4: Lopsided Tree (Diameter DOES NOT pass through root!)
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Lopsided Tree (Diameter Without Root) ═══[/bold yellow]"
    )
    try:
        # Root [1] -> right [2] (depth 1)
        # Root [1] -> left [3] -> left [4] -> [6] -> [8] (depth 4)
        #                      -> right [5] -> [7] -> [9] (depth 4)
        # Longest path is 8-6-4-3-5-7-9 = 6 edges!
        # Path through root 1 would only be 4 + 1 = 5 edges!
        raw_list4 = [1, 3, 2, 4, 5, None, None, 6, None, None, 7, 8, None, None, 9]
        tree4 = build_tree_from_list(raw_list4)
        expected4 = 6

        visualize_tree(tree4, title="Test 4 Off-Root Diameter Topology")
        got4 = solution.diameterOfBinaryTree(tree4)

        if got4 == expected4:
            console.print(
                f"[bold green]✔ TEST 4 PASSED:[/] Successfully found off-root diameter: {got4} edges"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 4 FAILED![/bold red]\n"
                    f"Expected: {expected4} edges (path does NOT touch root!)\n"
                    f"Got:      {got4}",
                    title="Off-Root Diameter Breakdown",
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
