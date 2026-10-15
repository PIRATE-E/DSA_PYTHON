"""
==============================================================================
PROBLEM HEADER & SCRIPT METADATA
==============================================================================
Problem:        LeetCode #297 — Serialize and Deserialize Binary Tree
Difficulty:     Hard
Topic:          05_trees
Domain:         Domain 4: Tree Construction & Serialization
File:           15_lc297_serialize_deserialize_tree.py

Problem Statement:
    Serialization is the process of converting a data structure or object into a
    sequence of bits so that it can be stored in a file or memory buffer, or
    transmitted across a network connection link to be reconstructed later in
    the same or another computer environment.

    Design an algorithm to serialize and deserialize a binary tree. There is no
    restriction on how your serialization/deserialization algorithm should work.
    You just need to ensure that a binary tree can be serialized to a string and
    this string can be deserialized to the original tree structure.

Key Invariant & Architectural Archetype:
    1. The Reversibility Contract:
       deserialize(serialize(root)) must produce an identical tree topology.

    2. Single-Traversal Uniqueness via Explicit Null Sentinels:
       Unlike LeetCode #105 (which needed both Preorder and Inorder arrays),
       a SINGLE traversal with explicit null markers (e.g., "#" or "null")
       uniquely identifies ANY binary tree without ambiguity!

    3. Codec Symmetry (Preorder DFS):
       - Serialization:
         Emits tokens in [Root -> Left -> Right] order.
         If node is None, emit "#".
         Collect tokens in a list and join with a delimiter: ",".join(tokens).
       - Deserialization:
         Consumes tokens in the exact same [Root -> Left -> Right] order.
         Split string by delimiter into a token stream.
         Wrap tokens in an iterator (iter(tokens)) or collections.deque for
         strict O(1) token consumption via next() or popleft().
         If token is "#", return None.
         Otherwise, create TreeNode(int(val)), and recursively wire left and right!

Constraints:
    - The number of nodes in the tree is in the range [0, 10^4].
    - -1000 <= Node.val <= 1000

Target Complexity:
    - Time:  O(N) for both serialize and deserialize (each node visited once).
    - Space: O(N) auxiliary space to hold the serialized string/tokens, plus
             O(H) call stack recursion space where H is tree height.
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
def build_tree_from_level_order(vals: list[int | None]) -> TreeNode | None:
    """Constructs a binary tree from a LeetCode-style level-order list."""
    if not vals or vals[0] is None:
        return None

    root = TreeNode(vals[0])
    queue: deque[TreeNode] = deque([root])
    idx = 1
    n = len(vals)

    while queue and idx < n:
        curr = queue.popleft()

        # Left child
        if idx < n and vals[idx] is not None:
            curr.left = TreeNode(vals[idx])  # type: ignore
            queue.append(curr.left)
        idx += 1

        # Right child
        if idx < n and vals[idx] is not None:
            curr.right = TreeNode(vals[idx])  # type: ignore
            queue.append(curr.right)
        idx += 1

    return root


def tree_to_level_order_list(root: TreeNode | None) -> list[int | None]:
    """Converts a binary tree into a LeetCode-style level-order list (trimmed trailing Nones)."""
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


def trees_are_identical(p: TreeNode | None, q: TreeNode | None) -> bool:
    """Recursively checks if two binary trees are structurally and value-wise identical."""
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    return trees_are_identical(p.left, q.left) and trees_are_identical(p.right, q.right)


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


def display_tree(root: TreeNode | None, title: str = "Binary Tree") -> None:
    """Displays the tree inside a styled Rich panel."""
    if not root:
        console.print(
            Panel("[dim italic]Empty Tree (None)[/]", title=title, border_style="dim")
        )
        return

    tree_lines = format_tree_ascii(root)
    tree_text = "\n".join(tree_lines)
    console.print(Panel(tree_text, title=title, border_style="cyan"))


def display_codec_diff(
    original_list: list[int | None],
    serialized_str: str,
    reconstructed_list: list[int | None],
    passed: bool,
    notes: str = "",
) -> None:
    """Renders a comparative diagnostic table contrasting original vs reconstructed tree."""
    table = Table(
        title="Codec Verification & Invariant Comparison",
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("Original Tree (Level-Order)", style="dim", overflow="fold")
    table.add_column("Serialized Stream", style="yellow", overflow="fold")
    table.add_column(
        "Reconstructed Tree",
        style="cyan" if passed else "bold red",
        overflow="fold",
    )
    table.add_column(
        "Verdict",
        style="bold green" if passed else "bold red",
        justify="center",
    )
    table.add_column("Diagnostic Notes", style="italic")

    # Truncate serialized string preview if too long
    stream_preview = (
        serialized_str if len(serialized_str) <= 45 else serialized_str[:42] + "..."
    )

    table.add_row(
        str(original_list),
        stream_preview,
        str(reconstructed_list),
        "PASS" if passed else "FAIL",
        notes,
    )
    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR CODEC HERE)
# ============================================================================
class Codec:
    """
    Your Codec object will be instantiated and called as such:
        ser = Codec()
        deser = Codec()
        ans = deser.deserialize(ser.serialize(root))

    HINT / ARCHITECTURAL GUIDANCE:
    1. Preorder Serialization:
       - Helper: dfs(node)
       - If node is None: append a sentinel marker (e.g., "#") to your list.
       - If node exists: append str(node.val), then dfs(node.left), then dfs(node.right).
       - Return delimiter-joined string: ",".join(tokens).

    2. Preorder Deserialization:
       - Split string: tokens = data.split(",")
       - Convert to an iterator: token_iter = iter(tokens)
         (Calling next(token_iter) consumes the next token in O(1) time).
       - Helper: dfs()
       - val = next(token_iter)
       - If val == "#": return None
       - Create node = TreeNode(int(val))
       - node.left = dfs()
       - node.right = dfs()
       - Return node
    """

    def serialize(self, root: TreeNode | None) -> str:
        """
        Encodes a tree to a single string.

        Args:
            root: Root of binary tree to serialize.

        Returns:
            Comma-delimited string representing the serialized tree.
        """
        result: list[str] = []

        def recur_pre_order(curr: TreeNode | None):
            nonlocal result
            if not curr:
                result.append("#")
                return
            result.append(str(curr.val))

            left = recur_pre_order(curr.left)
            right = recur_pre_order(curr.right)

        recur_pre_order(root)

        return ",".join(result)

    def deserialize(self, data: str) -> TreeNode | None:
        """
        Decodes your encoded data to tree.

        Args:
            data: Comma-delimited serialized string.

        Returns:
            Root of reconstructed binary tree.
        """
        # split the str using the delimeter

        tokens = data.split(",")
        token_iter = iter(tokens)

        def recur_pre_dfs():
            nonlocal token_iter
            curr_token = next(token_iter, None)

            if not curr_token or curr_token == "#":
                return

            curr_node = TreeNode(int(curr_token))

            left_node = recur_pre_dfs()
            right_node = recur_pre_dfs()

            curr_node.left = left_node
            curr_node.right = right_node

            return curr_node

        return recur_pre_dfs()


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark() -> None:
    """Executes offline test suite validating Codec correctness across standard and edge cases."""
    test_cases: list[dict] = [
        {
            "id": 1,
            "name": "Standard multi-level binary tree",
            "level_order": [1, 2, 3, None, None, 4, 5],
            "notes": "Classic LeetCode example with internal nodes and leaves.",
        },
        {
            "id": 2,
            "name": "Empty tree (None root)",
            "level_order": [],
            "notes": "Root is None; serializer and deserializer must handle empty gracefully.",
        },
        {
            "id": 3,
            "name": "Single root node",
            "level_order": [1],
            "notes": "Single node with two None children.",
        },
        {
            "id": 4,
            "name": "Left-skewed linear tree",
            "level_order": [1, 2, None, 3],
            "notes": "Degenerate tree shape where every node has only a left child.",
        },
        {
            "id": 5,
            "name": "Tree with negative and multi-digit values",
            "level_order": [-10, 9, 20, None, None, 15, 7],
            "notes": "Negative values and asymmetric child distribution.",
        },
    ]

    console.print(
        Panel.fit(
            "[bold green]LeetCode #297 — Serialize and Deserialize Binary Tree[/]\n"
            "[dim]Testing Codec reversibility: deserialize(serialize(root)) == root[/]",
            border_style="green",
        )
    )

    ser = Codec()
    deser = Codec()
    passed_count = 0

    for tc in test_cases:
        tc_id = tc["id"]
        tc_name = tc["name"]
        input_list = tc["level_order"]
        notes = tc["notes"]

        console.print(f"\n[bold yellow]▶ Running Test Case {tc_id}:[/] {tc_name}")

        # Build original tree
        original_root = build_tree_from_level_order(input_list)

        # Show input tree
        display_tree(original_root, title=f"Input Tree (Test Case {tc_id})")

        # Execute Codec
        try:
            serialized_str = ser.serialize(original_root)
            if serialized_str is None:
                serialized_str = ""

            reconstructed_root = deser.deserialize(serialized_str)
            reconstructed_list = tree_to_level_order_list(reconstructed_root)

            # Check if trees are structurally and value-wise identical
            is_match = trees_are_identical(original_root, reconstructed_root)
        except Exception as e:
            serialized_str = f"ERROR: {e!s}"
            reconstructed_list = []
            is_match = False
            notes = f"Exception raised: {e!s}"

        if is_match:
            passed_count += 1
            console.print(
                f"[bold green]✔ Test Case {tc_id} PASSED[/] [dim]— Reconstructed tree matches original.[/]"
            )
        else:
            console.print(
                f"[bold red]✘ Test Case {tc_id} FAILED[/] [dim]— Mismatch between original and reconstructed tree.[/]"
            )

        # Display Rich comparison diff
        display_codec_diff(
            original_list=input_list,
            serialized_str=serialized_str,
            reconstructed_list=reconstructed_list,
            passed=is_match,
            notes=notes,
        )

    # Final summary panel
    total_tests = len(test_cases)
    all_passed = passed_count == total_tests
    summary_color = "green" if all_passed else "yellow"

    console.print(
        Panel(
            f"[bold {summary_color}]Benchmark Summary: {passed_count}/{total_tests} tests passed.[/]\n"
            f"[dim]Run: python3 05_trees/code/tree_construction/15_lc297_serialize_deserialize_tree.py[/]",
            title="Execution Status",
            border_style=summary_color,
        )
    )


if __name__ == "__main__":
    run_benchmark()
