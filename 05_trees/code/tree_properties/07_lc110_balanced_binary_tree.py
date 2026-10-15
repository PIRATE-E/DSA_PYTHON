"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #110 — Balanced Binary Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 2: Structural Properties
File:           07_lc110_balanced_binary_tree.py

Problem Statement:
    Given a binary tree, determine if it is height-balanced.
    A height-balanced binary tree is defined as:
        A binary tree in which the left and right subtrees of EVERY node
        differ in height by no more than 1.

Constraints:
    - The number of nodes in the tree is in the range [0, 5000].
    - -10^4 <= Node.val <= 10^4

Target Complexity:
    - Time:  O(N) where N is the total number of nodes (single-pass bottom-up).
    - Space: O(H) where H is tree height for the recursion stack (O(log N) balanced, O(N) skewed).
==============================================================================
"""

from collections import deque
from operator import le
from typing import Optional
from rich.console import Console
from rich.panel import Panel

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
    Your implementation of LeetCode #110: Balanced Binary Tree.

    Architectural Hints & Invariants:
        - What is Height-Balanced?
            A binary tree is balanced if and only if for EVERY node in the tree:
                abs(height(left) - height(right)) <= 1
            and BOTH the left subtree and right subtree are also height-balanced.
        - The Naive O(N^2) Trap to AVOID:
            Calling a separate `height()` helper inside `isBalanced()` causes
            redundant traversals: the same subtrees are repeatedly visited from
            scratch at every ancestor level (O(N^2) worst case).
        - The Optimal O(N) Sentinel Short-Circuit Pattern:
            Combine height calculation and balance validation into a single
            postorder helper:
                1. If a node is None: return height 0.
                2. Recursively check left subtree:
                   - If it returns -1 (sentinel for unbalanced), abort and immediately return -1.
                3. Recursively check right subtree:
                   - If it returns -1, abort and immediately return -1.
                4. At current node:
                   - If abs(left_h - right_h) > 1: return -1 (mark unbalanced).
                   - Otherwise: return 1 + max(left_h, right_h) (valid height).
        - Final Check:
            If helper returns != -1, tree is balanced (True). Otherwise False.
    """

    def grab_height_or_blc_check(self, p_node: TreeNode | None) -> int:
        """
        Bottom-up postorder helper calculating subtree height while validating balance.

        Returns:
            - Valid scalar height (int >= 0) if the subtree rooted at `p_node` is balanced.
            - Error sentinel -1 if the subtree is unbalanced (|left_h - right_h| > 1).
        """
        # Base Case: Empty subtree has height 0 and is vacuously balanced
        if not p_node:
            return 0

        # Postorder Traversal: Recurse into left and right subtrees
        left_height = self.grab_height_or_blc_check(p_node.left)
        right_height = self.grab_height_or_blc_check(p_node.right)

        # Sentinel Propagation: If either child is unbalanced, bubble -1 up immediately
        if any(((left_height == -1), (right_height == -1))):
            return -1

        # Current Node Equilibrium Check: Heights must not differ by more than 1
        if abs(left_height - right_height) <= 1:
            return 1 + max(left_height, right_height)
        else:
            return -1

    def isBalanced(self, root: TreeNode | None) -> bool:
        """
        Determines if a binary tree is height-balanced.

        Complexity:
            - Time Complexity: O(N) where N is the number of nodes (each node visited once).
            - Space Complexity: O(H) for recursion stack (O(log N) balanced, O(N) skewed).

        Sentinel Invariant:
            - The helper returns a non-negative height (>= 0) for balanced trees.
            - It returns -1 if any subtree is unbalanced.
            - Therefore, `helper(root) >= 0` (or `!= -1`) correctly identifies balanced trees.
        """
        return (self.grab_height_or_blc_check(root)) >= 0


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #110: BALANCED BINARY TREE — TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing bottom-up sentinel early-exit validation on canonical, boundary, and deep trees[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4
    solution = Solution()

    # -------------------------------------------------------------------------
    # Test Suite 1: Canonical Balanced Tree [3, 9, 20, None, None, 15, 7]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Canonical Balanced Tree [3, 9, 20, None, None, 15, 7] ═══[/bold yellow]"
    )
    tree1 = build_tree_from_list([3, 9, 20, None, None, 15, 7])
    visualize_tree(tree1, title="Test 1 Tree (Expected: True / Balanced)")

    res1 = solution.isBalanced(tree1)
    if res1 is True:
        console.print(
            "[bold green]✔ TEST 1 PASSED:[/] Got True == Expected True (Balanced)"
        )
        passed_count += 1
    else:
        console.print(f"[bold red]❌ TEST 1 FAILED:[/] Expected True, got {res1}")

    # -------------------------------------------------------------------------
    # Test Suite 2: Canonical Unbalanced Tree [1, 2, 2, 3, 3, None, None, 4, 4]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Canonical Unbalanced Tree [1, 2, 2, 3, 3, None, None, 4, 4] ═══[/bold yellow]"
    )
    tree2 = build_tree_from_list([1, 2, 2, 3, 3, None, None, 4, 4])
    visualize_tree(tree2, title="Test 2 Tree (Expected: False / Left Heavy)")

    res2 = solution.isBalanced(tree2)
    if res2 is False:
        console.print(
            "[bold green]✔ TEST 2 PASSED:[/] Got False == Expected False (Unbalanced)"
        )
        passed_count += 1
    else:
        console.print(f"[bold red]❌ TEST 2 FAILED:[/] Expected False, got {res2}")

    # -------------------------------------------------------------------------
    # Test Suite 3: Boundary Tree (Empty Tree [])
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Boundary Tree (Empty Tree None) ═══[/bold yellow]"
    )
    tree3 = None
    visualize_tree(tree3, title="Test 3 Empty Tree (Expected: True)")

    res3 = solution.isBalanced(tree3)
    if res3 is True:
        console.print(
            "[bold green]✔ TEST 3 PASSED:[/] Empty tree correctly evaluated as True (Balanced)!"
        )
        passed_count += 1
    else:
        console.print(
            f"[bold red]❌ TEST 3 FAILED:[/] Empty tree expected True, got {res3}"
        )

    # -------------------------------------------------------------------------
    # Test Suite 4: Subtle Subtree Unbalanced (Root has delta 0, but subtrees unbalanced)
    # Tree: [1, 2, 2, 3, None, None, 3, 4, None, None, 4]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Subtle Deep Unbalanced Tree ═══[/bold yellow]"
    )
    tree4 = build_tree_from_list([1, 2, 2, 3, None, None, 3, 4, None, None, 4])
    visualize_tree(tree4, title="Test 4 Deep Subtree Unbalanced (Expected: False)")

    res4 = solution.isBalanced(tree4)
    if res4 is False:
        console.print(
            "[bold green]✔ TEST 4 PASSED:[/] Correctly detected deep sub-branch imbalance: False"
        )
        passed_count += 1
    else:
        console.print(
            f"[bold red]❌ TEST 4 FAILED:[/] Expected False (deep subtree tilted), got {res4}"
        )

    # -------------------------------------------------------------------------
    # Summary
    # -------------------------------------------------------------------------
    color = "green" if passed_count == total_count else "red"
    console.print(
        Panel(
            f"[bold {color}]FINAL BENCHMARK SCORE: {passed_count} / {total_count} SUITES PASSED[/bold {color}]",
            border_style=color,
        )
    )


if __name__ == "__main__":
    run_all_tests()
