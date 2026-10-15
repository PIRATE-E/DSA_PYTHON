"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #104 — Maximum Depth of Binary Tree
Difficulty:     Easy
Topic:          05_trees
Domain:         Domain 2: Structural Properties
File:           04_lc104_maximum_depth_of_binary_tree.py

Problem Statement:
    Given the root of a binary tree, return its maximum depth.
    A binary tree's maximum depth is the number of nodes along the longest path
    from the root node down to the farthest leaf node.

Constraints:
    - The number of nodes in the tree is in the range [0, 10^4].
    - -100 <= Node.val <= 100

Target Complexity:
    - Time:  O(N) where N is the number of nodes (every node visited once).
    - Space: O(H) where H is the tree height (O(log N) balanced, O(N) worst-case skewed).
==============================================================================
"""

from collections import deque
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
    Your implementation of LeetCode #104: Maximum Depth of Binary Tree.

    Architectural Hints & Invariants:
        - Base Case: What is the depth of an empty tree (root is None)?
        - Bottom-Up (Postorder Divide & Conquer):
            If you know the max depth of the left subtree (left_depth) and
            the max depth of the right subtree (right_depth), what is the
            depth of the current node?
        - Recurrence Formula:
            Depth(node) = 1 + max(Depth(node.left), Depth(node.right))
    """

    def _depth(self, t_node: TreeNode | None) -> int:
        """
        Bottom-Up Postorder Divide & Conquer helper.
        Base Case:
            Empty subtree has depth 0.
        Recurrence:
            Depth(node) = 1 + max(Depth(node.left), Depth(node.right))
        """
        if not t_node:
            return 0

        left_depth = self._depth(t_node.left)
        right_depth = self._depth(t_node.right)

        ## the calculated depth is :-
        actual_depth = 1 + max(left_depth, right_depth)
        return actual_depth

    def maxDepth(self, root: TreeNode | None) -> int:
        """Entry point calling bottom-up divide & conquer helper."""
        return self._depth(root)

    def maxDepth_direct(self, root: TreeNode | None) -> int:
        """
        PARADIGM 2: Direct Self-Recursive Postorder.
        Directly satisfies maxDepth signature without helper method.
        """
        if not root:
            return 0
        return 1 + max(self.maxDepth_direct(root.left), self.maxDepth_direct(root.right))

    def maxDepth_iterative_dfs(self, root: TreeNode | None) -> int:
        """
        PARADIGM 3: Manual Explicit LIFO Stack (Heap Stack).
        Stores (node, depth) tuples on an explicit heap list to avoid call-stack limits.
        Time: O(N), Space: O(H).
        """
        if not root:
            return 0

        stack: list[tuple[TreeNode, int]] = [(root, 1)]
        max_d = 0

        while stack:
            curr, depth = stack.pop()
            max_d = max(max_d, depth)
            if curr.right:
                stack.append((curr.right, depth + 1))
            if curr.left:
                stack.append((curr.left, depth + 1))

        return max_d

    def _max_depth_gen(self, node: TreeNode | None):
        """
        PARADIGM 4: Generator Coroutine with Delegation (PEP 380 yield from).
        Suspends current frame while subgenerators evaluate children.
        The child return value is unpacked from StopIteration.value into local variable.
        """
        if node is None:
            return 0

        left_depth = yield from self._max_depth_gen(node.left)
        right_depth = yield from self._max_depth_gen(node.right)

        return 1 + max(left_depth, right_depth)

    def maxDepth_generator(self, root: TreeNode | None) -> int:
        """Driver entry point executing the generator coroutine to completion."""
        gen = self._max_depth_gen(root)
        try:
            next(gen)
            return 0
        except StopIteration as e:
            return e.value


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #104: MAXIMUM DEPTH OF BINARY TREE — TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing depth calculation on balanced, skewed, and boundary trees[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4
    solution = Solution()

    # -------------------------------------------------------------------------
    # Test Suite 1: Canonical Asymmetric Tree [3, 9, 20, None, None, 15, 7]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Canonical Tree [3, 9, 20, None, None, 15, 7] ═══[/bold yellow]"
    )
    try:
        raw_list1 = [3, 9, 20, None, None, 15, 7]
        tree1 = build_tree_from_list(raw_list1)
        expected1 = 3
        got_rec = solution.maxDepth(tree1)
        got_dir = solution.maxDepth_direct(tree1)
        got_iter = solution.maxDepth_iterative_dfs(tree1)
        got_gen = solution.maxDepth_generator(tree1)

        visualize_tree(tree1, title="Test 1 Tree Structure")
        if got_rec == got_dir == got_iter == got_gen == expected1:
            console.print(
                f"[bold green]✔ TEST 1 PASSED:[/] All 4 paradigms returned {expected1} (Rec={got_rec}, Dir={got_dir}, Stack={got_iter}, Gen={got_gen})"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n"
                    f"Expected: {expected1}\n"
                    f"Rec:      {got_rec}\n"
                    f"Direct:   {got_dir}\n"
                    f"Stack:    {got_iter}\n"
                    f"Gen:      {got_gen}",
                    title="Invariant Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Degenerate Right-Skewed Branch [1, None, 2, None, 3, None, 4]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Right-Skewed Branch [1, None, 2, None, 3, None, 4] ═══[/bold yellow]"
    )
    try:
        raw_list2 = [1, None, 2, None, 3, None, 4]
        tree2 = build_tree_from_list(raw_list2)
        expected2 = 4
        got_rec = solution.maxDepth(tree2)
        got_dir = solution.maxDepth_direct(tree2)
        got_iter = solution.maxDepth_iterative_dfs(tree2)
        got_gen = solution.maxDepth_generator(tree2)

        visualize_tree(tree2, title="Test 2 Right-Skewed Tree Structure")
        if got_rec == got_dir == got_iter == got_gen == expected2:
            console.print(
                f"[bold green]✔ TEST 2 PASSED:[/] All 4 paradigms returned {expected2} (Rec={got_rec}, Stack={got_iter}, Gen={got_gen})"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED![/bold red]\n"
                    f"Expected: {expected2}\n"
                    f"Rec:      {got_rec}\n"
                    f"Stack:    {got_iter}\n"
                    f"Gen:      {got_gen}",
                    title="Skewed Breakdown",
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

        got_empty_rec = solution.maxDepth(tree_empty)
        got_empty_dir = solution.maxDepth_direct(tree_empty)
        got_empty_iter = solution.maxDepth_iterative_dfs(tree_empty)
        got_empty_gen = solution.maxDepth_generator(tree_empty)

        got_single_rec = solution.maxDepth(tree_single)
        got_single_dir = solution.maxDepth_direct(tree_single)
        got_single_iter = solution.maxDepth_iterative_dfs(tree_single)
        got_single_gen = solution.maxDepth_generator(tree_single)

        t3_failures = []
        if not (got_empty_rec == got_empty_dir == got_empty_iter == got_empty_gen == 0):
            t3_failures.append(f"Empty tree expected 0, got rec={got_empty_rec}, iter={got_empty_iter}, gen={got_empty_gen}")
        if not (got_single_rec == got_single_dir == got_single_iter == got_single_gen == 1):
            t3_failures.append(f"Single node tree expected 1, got rec={got_single_rec}, iter={got_single_iter}, gen={got_single_gen}")

        if not t3_failures:
            console.print("[bold green]✔ TEST 3 PASSED:[/] All 4 paradigms handle base cases cleanly (Empty: 0, Single: 1)!")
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
    # Test Suite 4: Left-Skewed Tree [1, 2, None, 3, None, 4]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Left-Skewed Deep Branch [1, 2, None, 3, None, 4] ═══[/bold yellow]"
    )
    try:
        raw_list4 = [1, 2, None, 3, None, 4]
        tree4 = build_tree_from_list(raw_list4)
        expected4 = 4
        got_rec = solution.maxDepth(tree4)
        got_dir = solution.maxDepth_direct(tree4)
        got_iter = solution.maxDepth_iterative_dfs(tree4)
        got_gen = solution.maxDepth_generator(tree4)

        visualize_tree(tree4, title="Test 4 Left-Skewed Tree Structure")
        if got_rec == got_dir == got_iter == got_gen == expected4:
            console.print(
                f"[bold green]✔ TEST 4 PASSED:[/] Left-skewed calculated correctly across all 4 paradigms: {expected4}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 4 FAILED![/bold red]\n"
                    f"Expected: {expected4}\n"
                    f"Rec:      {got_rec}\n"
                    f"Stack:    {got_iter}\n"
                    f"Gen:      {got_gen}",
                    title="Left Skewed Breakdown",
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
