"""
Problem: LeetCode #150 - Evaluate Reverse Polish Notation
URL: https://leetcode.com/problems/evaluate-reverse-polish-notation/
Difficulty: Medium
Category: Stacks & Queues (Topic 3)
Archetype: Archetype 2A (Expression Evaluation / Postfix Stack Machine)

Problem Statement:
You are given an array of strings `tokens` that represents an arithmetic expression in
a Reverse Polish Notation (RPN / Postfix).

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:
- The valid operators are '+', '-', '*', and '/'.
- Each operand may be an integer or another expression.
- The division between two integers always TRUNCATES TOWARD ZERO.
- There will not be any division by zero.
- The input represents a valid arithmetic expression in a reverse polish notation.
- The answer and all the intermediate calculations can be represented in a 32-bit integer.

Constraints:
- 1 <= tokens.length <= 10^4
- tokens[i] is either an operator: "+", "-", "*", or "/", or an integer in the range [-200, 200].

Complexity Targets:
- Time: O(N) single linear scan across N tokens.
- Space: O(N) auxiliary stack storing evaluated operands.
"""

from ast import main
from math import floor
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Callable

import operator

console = Console()

# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# No custom node classes required for array-backed expression evaluation.


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def render_rpn_trace_table(tokens: List[str], final_result: Optional[int]) -> None:
    """
    Renders an ASCII / Rich inspection summary panel for the evaluated RPN expression.
    """
    panel = Panel(
        f"[bold yellow]Tokens Input:[/bold yellow] {tokens}\n"
        f"[bold green]Computed Result:[/bold green] {final_result}",
        title="RPN Expression Execution Summary",
        border_style="cyan",
    )
    console.print(panel)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class Solution:
    """
    Evaluates an arithmetic expression written in Reverse Polish Notation (Postfix).

    ARCHITECTURAL DESIGN & INVARIANTS:
    ----------------------------------
    1. The Operand Stack:
       - The stack stores integer operands waiting to be processed.
       - If token is an operand (a positive or negative number string):
         Convert it to integer and push onto the stack.

    2. The Operator Reduction Dance:
       - If token is an operator ('+', '-', '*', '/'):
         * Pop the TOP element as the RIGHT operand: b = stack.pop()
         * Pop the NEXT element as the LEFT operand:  a = stack.pop()
         * Compute the result: a (op) b
         * Push the computed result back onto the stack!

    3. ⚠️ Critical Order & Truncation Traps:
       - Non-commutative operations:
         * Subtraction: must be (a - b), NOT (b - a)!
         * Division:    must be (a / b), NOT (b / a)!
       - Division Truncation Toward Zero:
         * In Python, `-3 // 2` evaluates to `-2` (floor division towards -infinity).
         * LeetCode requires truncation TOWARD ZERO (`-3 / 2 = -1.5` -> `-1`).
         * In Python, use `int(a / b)` or `int(float(a) / b)` to truncate toward zero.

    4. Final Invariant:
       - When the loop completes, exactly ONE integer remains on the stack: stack[0].
    """

    def _plus(self, a: int, b: int) -> int:
        return a + b

    def _mul(self, a: int, b: int) -> int:
        return a * b

    # NOTE: must be carefull about the order of the a, and b in the minus and divide !!

    def _minus(self, a: int, b: int) -> int:
        return b - a

    def _divide(self, a: int, b: int) -> int:
        return int(b / a)

    def evalRPN(self, tokens: List[str]) -> int:
        """
        Evaluates the RPN tokens list and returns the final integer result.
        """
        # TODO: Implement using an operand stack

        ## using builtins for the leetcode but i would keep this !!
        # operands: dict[str, Callable[[int, int], int]] = {
        #     "+": self._plus,
        #     "*": self._mul,
        #     "-": self._minus,
        #     "/": self._divide,
        # }
        #

        operands: dict[str, Callable[[int, int], int]] = {
            "+": operator.add,
            "*": operator.mul,
            "-": operator.sub,
            "/": lambda b, a: int(b / a),
        }

        ## ask ai to should i not use another space of o(n)
        main_stack: list[int] = []

        for _, token in enumerate(tokens):
            call_operator = operands.get(token)
            if not main_stack:
                if call_operator:
                    ## that is not valid input !! because to operate operations we required at least 2 operands
                    return -1
                else:
                    main_stack.append(int(token))

            ### now the values are in the main stack !!
            elif len(main_stack) < 2 and call_operator:
                # it must be atleast 2 !!
                return -1
            elif len(main_stack) >= 2 and call_operator:
                left = main_stack.pop()
                right = main_stack.pop()
                final: int = call_operator(right, left)
                main_stack.append(final)
            else:
                main_stack.append(int(token))

        return main_stack[-1]


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE ()
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #150: Evaluate Reverse Polish Notation — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )
    solver = Solution()

    test_cases = [
        # Case 1: Simple addition and multiplication: ((2 + 1) * 3) = 9
        {
            "tokens": ["2", "1", "+", "3", "*"],
            "expected": 9,
            "description": "Simple Add & Multiply ((2 + 1) * 3)",
        },
        # Case 2: Division and addition with positive truncation: (4 + (13 / 5)) = 6
        {
            "tokens": ["4", "13", "5", "/", "+"],
            "expected": 6,
            "description": "Positive Division Truncation (4 + (13 / 5) = 4 + 2)",
        },
        # Case 3: Complex nested multi-operator sequence
        {
            "tokens": [
                "10",
                "6",
                "9",
                "3",
                "+",
                "-11",
                "*",
                "/",
                "*",
                "17",
                "+",
                "5",
                "+",
            ],
            "expected": 22,
            "description": "Complex Nested Multi-Token Sequence",
        },
        # Case 4: Negative division truncation toward zero: 10 / -3 = -3 (NOT -4)
        {
            "tokens": ["10", "-3", "/"],
            "expected": -3,
            "description": "Negative Division Truncation Toward Zero (10 / -3 = -3.33 -> -3)",
        },
        # Case 5: Single element expression
        {"tokens": ["42"], "expected": 42, "description": "Single Token Edge Case"},
        # Case 6: Subtraction order sensitivity: 4 - 3 = 1
        {
            "tokens": ["4", "3", "-"],
            "expected": 1,
            "description": "Subtraction Order Sensitivity (a - b vs b - a)",
        },
    ]

    all_passed = True
    for i, test in enumerate(test_cases, 1):
        console.print(
            f"\n[bold yellow]─── Test Case {i}: {test['description']} ───[/bold yellow]"
        )
        tokens = test["tokens"]
        expected = test["expected"]

        actual = solver.evalRPN(tokens)
        render_rpn_trace_table(tokens, actual)

        if actual == expected:
            console.print(f"[green]✔ Test Case {i} Passed! (Got {actual})[/green]")
        else:
            console.print(
                f"[bold red]✘ Test Case {i} FAILED![/bold red] Expected [cyan]{expected}[/cyan], got [red]{actual}[/red]"
            )
            all_passed = False

    console.print("\n" + "=" * 50)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL 6 BENCHMARK TEST CASES PASSED! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST CASES FAILED. Review your operator handling and zero-truncation![/bold red]"
        )
    console.print("=" * 50)


if __name__ == "__main__":
    run_benchmark()
