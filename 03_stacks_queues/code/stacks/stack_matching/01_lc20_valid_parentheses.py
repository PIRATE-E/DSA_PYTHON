"""
Problem: Valid Parentheses (LeetCode #20)
Difficulty: Easy
Topic: 03_stacks_queues
Subpackage: 03_stacks_queues/code/stack_matching/

Problem Statement:
Given a string 's' containing just the characters '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

Constraints:
• 1 <= s.length <= 10^4
• s consists of parentheses only '()[]{}'.
• Time Complexity Target: O(N) single pass.
• Space Complexity Target: O(N) auxiliary stack space in worst case (e.g., all opening brackets).
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


# ==============================================================================
# 🛑 SECTION 1: LEETCODE ENVIRONMENT (DO NOT MODIFY / BUILT-IN)
# ==============================================================================
# LeetCode 20 operates directly on strings and returns a boolean.
# No custom node or list classes required for this problem.


# ==============================================================================
# 🛑 SECTION 2: LOCAL TEST HARNESS & DIAGNOSTIC VISUALIZERS
# ==============================================================================
def inspect_parentheses_trace(s: str) -> None:
    """
    Diagnostic visualizer: Traces character processing to help diagnose mismatches.
    """
    table = Table(title=f"Parentheses Trace Inspection for: '{s}'", show_lines=True)
    table.add_column("Step", justify="center", style="cyan", width=6)
    table.add_column("Char", justify="center", style="bold yellow", width=8)
    table.add_column("Type", justify="center", style="magenta", width=12)
    table.add_column("Rule / Expected Action", justify="left", style="white")

    matching = {")": "(", "}": "{", "]": "["}
    for idx, ch in enumerate(s):
        if ch in "({[":
            table.add_row(
                str(idx + 1),
                ch,
                "OPEN",
                "Push to stack (awaits matching closing bracket)",
            )
        elif ch in matching:
            table.add_row(
                str(idx + 1),
                ch,
                "CLOSE",
                f"Pop top of stack; must match expected '{matching[ch]}'",
            )
        else:
            table.add_row(
                str(idx + 1), ch, "INVALID", "Unexpected character outside grammar"
            )
    console.print(table)


# ==============================================================================
# 🎯 SECTION 3: YOUR WORKSPACE (WRITE YOUR SOLUTION HERE)
# ==============================================================================
class Solution:
    def isValid(self, s: str) -> bool:
        """
        Determines if a string of bracket delimiters is syntactically valid.

        Input:
            s: String containing only '()[]{}'
        Returns:
            True if all brackets match symmetrically and LIFO order is preserved; False otherwise.

        Architectural Workflow:
        1. Base check: Can an odd-length string ever be completely matched?
        2. Set up a matching hash map {closing_bracket: opening_bracket} for O(1) symmetry checks.
        3. Iterate through characters in 's':
           - If opening bracket: push onto stack.
           - If closing bracket: check if stack is empty (orphan closing) or if top doesn't match.
        4. Final check: Is stack completely empty (no lingering unclosed brackets)?
        """
        # 👇 YOUR CODE GOES HERE 👇
        if len(s) % 2 != 0 or len(s) == 0:
            return False

        bracket_mapping = {
            "}": "{",
            "]": "[",
            ")": "(",
        }

        string_stack: list[str] = []
        for up_comming_bracket in s:
            # check for the len of the bracket stack and not allow to insert closing first !!
            if len(string_stack) < 1:
                # how can it is symmetrical if this is closing
                if up_comming_bracket in string_stack:
                    return False
                # append the opening_bracket in the stack
                string_stack.append(up_comming_bracket)
            else:
                # if this is closing arrives after 1 item check which item corresponds
                if bracket_mapping.get(up_comming_bracket) == string_stack[-1]:
                    _C = string_stack.pop()
                    # Cleaned for submission: print(f"valid pair of **having=={_C} **up_comming_bracket=={up_comming_bracket}")
                else:
                    # this is opening_bracket arrives
                    string_stack.append(up_comming_bracket)

        return len(string_stack) == 0


# ==============================================================================
# 🧪 SECTION 4: LOCAL BENCHMARK TEST RUNNER
# ==============================================================================
if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (id, input_string, expected_output, description)
        (1, "()", True, "Simple single pair of round parentheses"),
        (2, "()[]{}", True, "Multiple consecutive valid pairs of different types"),
        (3, "(]", False, "Mismatched closing bracket type"),
        (4, "([)]", False, "Interleaved brackets violating LIFO nesting invariant"),
        (5, "{[]}", True, "Properly nested multiple bracket layers"),
        (6, "[", False, "Single orphan opening bracket (stack not empty at end)"),
        (7, "]", False, "Single orphan closing bracket (pop attempted on empty stack)"),
        (8, "(((((((((())))))))))", True, "Deep symmetrical nesting"),
        (9, "((()", False, "Partial match with unclosed opening brackets"),
        (10, "){", False, "Closing before opening"),
    ]

    console.print(
        Panel("[bold cyan]🚀 LeetCode #20: Valid Parentheses Test Suite[/bold cyan]")
    )

    passed = 0
    for test_id, s, expected, desc in test_cases:
        actual = solver.isValid(s)
        is_pass = actual == expected
        if is_pass:
            passed += 1
            console.print(
                f"[green]✓ Test {test_id:02d} Passed:[/green] {desc} (Input: '{s}')"
            )
        else:
            console.print(f"[red]✗ Test {test_id:02d} Failed:[/red] {desc}")
            console.print(f"   [yellow]Input:[/yellow] '{s}'")
            console.print(
                f"   [yellow]Expected:[/yellow] {expected} | [red]Actual:[/red] {actual}"
            )
            inspect_parentheses_trace(s)

    console.print(f"\n[bold]{passed}/{len(test_cases)} Tests Passed[/bold]")
