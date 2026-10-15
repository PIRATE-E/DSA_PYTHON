"""
==============================================================================
LEETCODE #94: BINARY TREE INORDER TRAVERSAL
==============================================================================
Problem Statement:
    Given the root of a binary tree, return the inorder traversal of its
    nodes' values.

    Inorder Traversal visits nodes in the following order:
        LEFT Subtree  ──►  CURRENT Node  ──►  RIGHT Subtree

Constraints:
    - The number of nodes in the tree is in the range [0, 100].
    - -100 <= Node.val <= 100

Complexity Targets:
    - Time Complexity:  O(N) — Every node must be visited exactly once.
    - Space Complexity:
        * Balanced Tree: O(log N) auxiliary call stack space.
        * Skewed Tree:   O(N) auxiliary call stack space.

Follow-up:
    Recursive solution is fundamental; iterative solution uses an explicit stack.
==============================================================================
"""

from collections import deque
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / BARE STRUCTURES (DO NOT MODIFY)
# ============================================================================
class TreeNode:
    """Bare binary tree node definition."""

    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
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
    Your implementation of LeetCode #94: Binary Tree Inorder Traversal.
    Implement inorderTraversal() to return a list of node values.

    Recall the Inorder Invariant:
        1. Explore LEFT subtree completely
        2. Record CURRENT node value
        3. Explore RIGHT subtree completely
    """

    def _traverse_in(self, t_node: TreeNode | None, running_source: list[int]):
        """Recursive DFS implementation using a shared mutable accumulator list."""
        if not t_node:
            return
        self._traverse_in(t_node.left, running_source)
        running_source.append(t_node.val)
        self._traverse_in(t_node.right, running_source)

    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        """Recursive entry point."""
        result: list[int] = []
        self._traverse_in(root, result)
        return result

    # ---------------- manual stack ----------------------
    def inorderTraversal_iterative(self, root: TreeNode | None) -> list[int]:
        """
        Iterative explicit stack implementation (The Left-Spine Walk).
        Directly mimics the operating system call stack on the heap to avoid recursion limits.

        The 3-Phase State Machine:
          Phase 1: Drill down the entire left spine, pushing ancestors to stack.
          Phase 2: Left wing is exhausted; pop finished ancestor and record value.
          Phase 3: Hand off to right subtree.
        """
        result: list[int] = []
        stack: list[TreeNode] = []
        current: TreeNode | None = root

        # Loop runs as long as work remains:
        # 1. `current` holds an unvisited subtree to descend into, OR
        # 2. `stack` holds pending ancestors whose left subtrees just finished.
        while current or stack:
            # PHASE 1 — Walk the entire LEFT spine.
            # Pushes nodes to stack, exactly like the CPU pushing call frames at `dfs(curr.left)`.
            while current:
                stack.append(current)
                current = current.left

            # PHASE 2 — Left is exhausted. The top of the stack is the node
            # whose LEFT subtree is 100% completed. Record it (the "NODE" step).
            current = stack.pop()
            result.append(current.val)

            # PHASE 3 — Hand off to the right subtree.
            # If current.right is None, the next iteration skips Phase 1 and pops the next ancestor.
            current = current.right

        return result

    # ---------------- generator coroutine (PEP 380) ----------------------
    def _inorder_generator(self, curr: TreeNode | None):
        """
        PARADIGM 3: Generator streaming DFS using PEP 380 delegation (`yield from`).
        Yields node values on-demand without allocating intermediate lists.
        Suspends the generator frame on the heap between consecutive yields.
        """
        if not curr:
            return
        yield from self._inorder_generator(curr.left)
        yield curr.val
        yield from self._inorder_generator(curr.right)

    def inorderTraversal_generator(self, root: TreeNode | None) -> list[int]:
        """Consumes the lazy generator stream into a complete list."""
        return list(self._inorder_generator(root))


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #94: BINARY TREE INORDER TRAVERSAL — TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing 3 paradigms: Recursive DFS, Iterative Left-Spine Stack, and Generator Coroutine[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4
    solution = Solution()

    # -------------------------------------------------------------------------
    # Test Suite 1: Canonical LeetCode Sequence [1, None, 2, 3]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Canonical Asymmetric Tree [1, None, 2, 3] ═══[/bold yellow]"
    )
    try:
        raw_list1 = [1, None, 2, 3]
        tree1 = build_tree_from_list(raw_list1)
        expected1 = [1, 3, 2]
        got1 = solution.inorderTraversal(tree1)
        got1_iter = solution.inorderTraversal_iterative(tree1)
        got1_gen = solution.inorderTraversal_generator(tree1)

        visualize_tree(tree1, title="Test 1 Tree Structure")
        if got1 == expected1 and got1_iter == expected1 and got1_gen == expected1:
            console.print(
                f"[bold green]✔ TEST 1 PASSED:[/] All 3 paradigms match: Rec {got1} == Iter {got1_iter} == Gen {got1_gen} == Expected {expected1}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n"
                    f"Expected:  {expected1}\n"
                    f"Recursive: {got1}\n"
                    f"Iterative: {got1_iter}\n"
                    f"Generator: {got1_gen}",
                    title="Invariant Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Boundary Trees (Empty Tree & Single Node)
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Boundary Trees (Empty & Single Node) ═══[/bold yellow]"
    )
    try:
        tree_empty = build_tree_from_list([])
        tree_single = build_tree_from_list([42])

        got_empty = solution.inorderTraversal(tree_empty)
        got_empty_iter = solution.inorderTraversal_iterative(tree_empty)
        got_empty_gen = solution.inorderTraversal_generator(tree_empty)

        got_single = solution.inorderTraversal(tree_single)
        got_single_iter = solution.inorderTraversal_iterative(tree_single)
        got_single_gen = solution.inorderTraversal_generator(tree_single)

        t2_failures = []
        if not (got_empty == got_empty_iter == got_empty_gen == []):
            t2_failures.append(
                f"Empty tree expected [], got rec={got_empty}, iter={got_empty_iter}, gen={got_empty_gen}"
            )
        if not (got_single == got_single_iter == got_single_gen == [42]):
            t2_failures.append(
                f"Single node tree expected [42], got rec={got_single}, iter={got_single_iter}, gen={got_single_gen}"
            )

        if not t2_failures:
            console.print(
                "[bold green]✔ TEST 2 PASSED:[/] All 3 paradigms handle base cases cleanly (Empty: [], Single: [42])!"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED![/bold red]\n" + "\n".join(t2_failures),
                    title="Boundary Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 2 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 3: Full Symmetric Tree [4, 2, 6, 1, 3, 5, 7]
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Full Symmetric Tree (BST Shape) ═══[/bold yellow]"
    )
    try:
        raw_list3 = [4, 2, 6, 1, 3, 5, 7]
        tree3 = build_tree_from_list(raw_list3)
        expected3 = [1, 2, 3, 4, 5, 6, 7]
        got3 = solution.inorderTraversal(tree3)
        got3_iter = solution.inorderTraversal_iterative(tree3)
        got3_gen = solution.inorderTraversal_generator(tree3)

        visualize_tree(tree3, title="Test 3 Tree Structure")
        if got3 == expected3 and got3_iter == expected3 and got3_gen == expected3:
            console.print(
                f"[bold green]✔ TEST 3 PASSED:[/] All 3 paradigms yielded sorted array {got3}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 3 FAILED![/bold red]\n"
                    f"Expected:  {expected3}\n"
                    f"Recursive: {got3}\n"
                    f"Iterative: {got3_iter}\n"
                    f"Generator: {got3_gen}",
                    title="Symmetric Breakdown",
                    border_style="red",
                )
            )
    except Exception as e:
        console.print(f"[bold red]TEST 3 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 4: Left-Skewed Tree [3, 2, None, 1] (Stack Depth Test)
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Left-Skewed Deep Branch [3, 2, None, 1] ═══[/bold yellow]"
    )
    try:
        raw_list4 = [3, 2, None, 1]
        tree4 = build_tree_from_list(raw_list4)
        expected4 = [1, 2, 3]
        got4 = solution.inorderTraversal(tree4)
        got4_iter = solution.inorderTraversal_iterative(tree4)
        got4_gen = solution.inorderTraversal_generator(tree4)

        visualize_tree(tree4, title="Test 4 Left-Skewed Tree Structure")
        if got4 == expected4 and got4_iter == expected4 and got4_gen == expected4:
            console.print(
                f"[bold green]✔ TEST 4 PASSED:[/] Left-skewed unwound correctly across all 3 paradigms: {got4}"
            )
            passed_count += 1
        else:
            console.print(
                Panel(
                    f"[bold red]TEST 4 FAILED![/bold red]\n"
                    f"Expected:  {expected4}\n"
                    f"Recursive: {got4}\n"
                    f"Iterative: {got4_iter}\n"
                    f"Generator: {got4_gen}",
                    title="Skewed Breakdown",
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
