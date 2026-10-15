"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #102 — Binary Tree Level Order Traversal
Difficulty:     Medium
Topic:          05_trees
Domain:         Domain 1: Traversals (BFS / Level-Order)
File:           02_lc102_binary_tree_level_order_traversal.py

Problem Statement:
    Given the root of a binary tree, return the level order traversal of its
    nodes' values. (i.e., from left to right, level by level).

Constraints:
    - The number of nodes in the tree is in the range [0, 2000].
    - -1000 <= Node.val <= 1000

Target Complexity:
    - Time:  O(N) where N is the total number of nodes (each node enqueued and dequeued once).
    - Space: O(W) where W is the maximum width of the tree. In the worst case (full binary tree),
             the widest bottom level holds ~N/2 nodes -> O(N) auxiliary queue space.
==============================================================================
"""

from collections import deque
import queue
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


def display_level_order_diff(
    tree_input: list[int | None],
    expected: list[list[int]],
    actual: list[list[int]],
    passed: bool,
) -> None:
    """Displays a failure or success summary table contrasting expected vs actual."""
    status_style = "[bold green]PASS[/]" if passed else "[bold red]FAIL[/]"
    table = Table(title=f"Test Result: {status_style}", show_header=True)
    table.add_column("Input List", style="cyan")
    table.add_column("Expected Groups", style="green")
    table.add_column("Actual Groups", style="yellow" if passed else "red")
    table.add_column("Verdict", style="bold")

    table.add_row(
        str(tree_input),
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
    Your implementation of LeetCode #102: Binary Tree Level Order Traversal.

    Architectural Hints & Invariants:
        1. Boundary / Base Case:
           - What if `root` is None (empty tree)?
           - Return an empty list: `[]`.

        2. FIFO Queue Engine:
           - Initialize a queue with the root node: `queue = deque([root])`.
           - Initialize the master result container: `result = []`.

        3. Level Snapshot Isolation State Machine:
           - Outer loop: `while queue:`
               a. Freeze the count of nodes currently on this level:
                  `level_size = len(queue)`
               b. Initialize an accumulator list for this specific level:
                  `current_level = []`
               c. Drain EXACTLY that frozen count using a fixed counter loop:
                  `for _ in range(level_size):`
                      - Pop the oldest node from the front of the queue:
                        `curr = queue.popleft()`
                      - Record its value:
                        `current_level.append(curr.val)`
                      - Enqueue existing children to the BACK (right) of the queue:
                        `if curr.left: queue.append(curr.left)`
                        `if curr.right: queue.append(curr.right)`
               d. Append the finished level list to `result`:
                  `result.append(current_level)`

        4. Termination:
           - Once the queue is completely drained, return `result`.
    """

    def levelOrder(self, root: Optional[TreeNode]) -> list[list[int]]:
        # ====================================================================
        # TODO: Implement your solution here.
        # ====================================================================
        if not root:
            return []

        result: list[list[int]] = []

        level_queue = deque([root])
        ## bfs start from the queue at len = 1

        ## process level by level !! (and nodes got added dynamically)
        while level_queue:
            level_q_len = len(level_queue)
            ## same level nodes from left to right !!
            same_level: list[int] = []

            for l in range(level_q_len):
                ## pop from left and add into the same level !!
                curr_node = level_queue.popleft()
                same_level.append(curr_node.val)

                ## now if the current level's particular node got child add them at very end of the queue !!
                if curr_node.left:
                    level_queue.append(curr_node.left)

                if curr_node.right:
                    level_queue.append(curr_node.right)
            result.append(same_level)
        return result


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE
# ============================================================================
def run_benchmark() -> None:
    """Executes offline verification tests with rich diagnostic outputs."""
    console.rule(
        "[bold cyan]LeetCode #102 — Binary Tree Level Order Traversal Benchmark[/]"
    )

    test_cases = [
        {
            "name": "Case 1: Standard Balanced Multi-Level Tree",
            "input": [3, 9, 20, None, None, 15, 7],
            "expected": [[3], [9, 20], [15, 7]],
            "description": "Level 0 has [3], Level 1 has [9, 20], Level 2 has [15, 7].",
        },
        {
            "name": "Case 2: Single Node Tree",
            "input": [1],
            "expected": [[1]],
            "description": "A single root node should return a single group [[1]].",
        },
        {
            "name": "Case 3: Empty Tree",
            "input": [],
            "expected": [],
            "description": "An empty root (None) must return an empty list [].",
        },
        {
            "name": "Case 4: Skewed Left-Heavy Tree",
            "input": [1, 2, None, 3, None, 4],
            "expected": [[1], [2], [3], [4]],
            "description": "Linear degenerate chain should yield one element per tier.",
        },
        {
            "name": "Case 5: Complete 3-Level Binary Tree",
            "input": [1, 2, 3, 4, 5, 6, 7],
            "expected": [[1], [2, 3], [4, 5, 6, 7]],
            "description": "All internal nodes have both children; powers of 2 (1, 2, 4).",
        },
    ]

    solver = Solution()
    all_passed = True

    for i, test in enumerate(test_cases, 1):
        console.print(f"\n[bold yellow]─── Running {test['name']} ───[/]")
        console.print(f"[dim]{test['description']}[/]")

        tree = build_tree_from_list(test["input"])
        display_tree(tree, title=f"Input Tree (Case {i})")

        actual = solver.levelOrder(tree)
        passed = actual == test["expected"]

        if not passed:
            all_passed = False

        display_level_order_diff(
            tree_input=test["input"],
            expected=test["expected"],
            actual=actual,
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
