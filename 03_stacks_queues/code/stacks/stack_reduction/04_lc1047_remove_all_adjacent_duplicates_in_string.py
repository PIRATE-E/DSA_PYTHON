"""
Problem: Remove All Adjacent Duplicates In String (LeetCode #1047)
Difficulty: Easy
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_reduction/

Problem Statement:
You are given a string 's' consisting of lowercase English letters.
A duplicate removal consists of choosing two adjacent and equal letters and removing them.

We repeatedly make duplicate removals on 's' until we no longer can.
Return the final string after all such duplicate removals have been made.
It can be proven that the answer is unique.

Example 1:
    Input: s = "abbaca"
    Output: "ca"
    Explanation:
    - Remove "bb" -> "aaca"
    - Now "aa" become adjacent! Remove "aa" -> "ca"
    - No more adjacent duplicates exist.

Example 2:
    Input: s = "azxxzy"
    Output: "ay"

Constraints:
• 1 <= s.length <= 10^5
• s consists of lowercase English letters.
• Time Complexity Target: O(N) single linear pass.
• Space Complexity Target: O(N) auxiliary stack space.
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 1047 operates directly on strings and returns a string.
# No custom node or list classes required for this problem.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_duplicate_reduction_trace(s: str) -> None:
    """
    Diagnostic visualizer: Steps through character processing to trace
    adjacent collisions and cascading stack pops.
    """
    table = Table(
        title=f"Adjacent Duplicate Collision Trace for: '{s}'", show_lines=True
    )
    table.add_column("Step", justify="center", style="cyan", width=6)
    table.add_column("Char", justify="center", style="bold yellow", width=8)
    table.add_column("Stack Top Before", justify="center", style="magenta", width=16)
    table.add_column("Collision Nature / Action", justify="left", style="white")
    table.add_column("Stack After", justify="center", style="green", width=18)

    stack = []
    for idx, ch in enumerate(s):
        top_before = f"'{stack[-1]}'" if stack else "EMPTY"
        if stack and stack[-1] == ch:
            stack.pop()
            action = (
                f"[bold red]COLLISION![/bold red] '{ch}' matches top '{ch}' -> Pop pair"
            )
        else:
            stack.append(ch)
            action = f"[cyan]No match[/cyan] -> Push '{ch}'"
        stack_after = "".join(stack) if stack else "EMPTY"
        table.add_row(str(idx + 1), ch, top_before, action, stack_after)

    console.print(table)
    console.print(
        f"[bold green]Final Reduced String:[/bold green] '{"".join(stack)}'\n"
    )


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def removeDuplicates(self, s: str) -> str:
        """
        Removes all adjacent equal letters repeatedly until no adjacent duplicates remain.

        Input:
            s: A string of lowercase English letters.
        Returns:
            The unique irreducible string after all adjacent pair annihilations.

        Architectural Workflow:
        1. Initialize an empty character stack: stack = []
        2. Iterate through each character 'ch' in 's':
           - If stack is non-empty AND stack[-1] == ch:
               -> Two adjacent identical characters collided!
               -> Pop the top character from the stack.
           - Else:
               -> Push 'ch' onto the stack.
        3. Return "".join(stack).
        """
        # 👇 YOUR CODE GOES HERE 👇

        unique_stack: list[str] = []
        for _, char in enumerate(s):
            if unique_stack and char == unique_stack[-1]:
                _dub = unique_stack.pop()

            else:
                unique_stack.append(char)

        return "".join(unique_stack)


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (id, input_string, expected_output, description)
        (
            1,
            "abbaca",
            "ca",
            "Canonical cascading removal (bb vanishes, then aa vanishes)",
        ),
        (2, "azxxzy", "ay", "Cascading nested removal (xx -> zz -> ay)"),
        (3, "a", "a", "Single character (no duplicates possible)"),
        (4, "aa", "", "Single duplicate pair (complete annihilation)"),
        (5, "aaa", "a", "Odd triple (aa vanishes, leaves single a)"),
        (6, "aaaa", "", "Quadruple (two consecutive pairs vanish)"),
        (7, "abcdef", "abcdef", "All distinct characters (zero collisions)"),
        (8, "abccba", "", "Perfect palindrome total collapse to empty string"),
        (9, "mississippi", "m", "Multi-layer cascading word reduction"),
        (10, "baab", "", "Symmetrical outward collapse"),
    ]

    console.print(
        Panel(
            "[bold cyan]🚀 LeetCode #1047: Remove All Adjacent Duplicates Test Suite[/bold cyan]"
        )
    )

    passed = 0
    for test_id, s, expected, desc in test_cases:
        actual = solver.removeDuplicates(s)
        is_pass = actual == expected
        if is_pass:
            passed += 1
            console.print(
                f"[green]✓ Test {test_id:02d} Passed:[/green] {desc} (Output: '{actual}')"
            )
        else:
            console.print(f"[red]✗ Test {test_id:02d} Failed:[/red] {desc}")
            console.print(f"   [yellow]Input:[/yellow] '{s}'")
            console.print(
                f"   [yellow]Expected:[/yellow] '{expected}' | [red]Actual:[/red] '{actual}'"
            )
            inspect_duplicate_reduction_trace(s)

    console.print(f"\n[bold]{passed}/{len(test_cases)} Tests Passed[/bold]")
