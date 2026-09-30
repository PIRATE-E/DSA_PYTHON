"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #225: Implement Stack using Queues)
==============================================================================
Problem:
    Implement a last-in-first-out (LIFO) stack using only standard operations
    of a queue (push to back, peek/pop from front, size, and is empty).

    Implement the MyStack class:
    * MyStack() Initializes the object.
    * void push(int x) Pushes element x to the top of the stack.
    * int pop() Removes the element on the top of the stack and returns it.
    * int top() Returns the element on the top of the stack.
    * boolean empty() Returns true if the stack is empty, false otherwise.

Constraints:
    * 1 <= x <= 9
    * At most 100 calls will be made to push, pop, top, and empty.
    * All the calls to pop and top are valid.

Allowed Queue Operations Invariant:
    * Push to back:  queue.append(x)
    * Pop from front: queue.popleft()
    * Peek from front: queue[0]
    * Size check:     len(queue)
    * Empty check:    len(queue) == 0 (or not queue)
    * FORBIDDEN: queue.pop() (pop from rear) or queue[-1] (peek from rear)

Complexity Targets:
    * Time Complexity:  O(N) for push(x) via cyclic rotation, O(1) for pop/top/empty
    * Space Complexity: O(N) using a single collections.deque
==============================================================================
"""

import sys
from collections import deque
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# (No custom node classes needed; standard collections.deque is used as the queue)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================


def visualize_stack_queue_state(
    operation_name: str,
    arg: int | None,
    current_queue: list[int],
    result: int | bool | None,
) -> None:
    """
    Renders an ASCII diagram and state table showing the internal queue state
    where index 0 (Front) represents the Top of the stack.
    """
    arg_str = f"({arg})" if arg is not None else "()"
    console.print(f"\n[bold cyan]▶ Operation: {operation_name}{arg_str}[/bold cyan]")

    table = Table(
        title="Internal Queue State (FIFO simulating LIFO)",
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("Queue Slot", justify="center", style="dim")
    table.add_column("Value", justify="center")
    table.add_column("Stack Role", justify="center")

    if not current_queue:
        table.add_row("--", "-- (Empty Queue)", "Empty Stack")
    else:
        for idx, val in enumerate(current_queue):
            role_label = (
                "[bold green]FRONT (Stack TOP)[/bold green]"
                if idx == 0
                else (
                    "[dim]Rear (Stack BOTTOM)[/dim]"
                    if idx == len(current_queue) - 1
                    else "Intermediate"
                )
            )
            table.add_row(str(idx), str(val), role_label)

    console.print(table)
    if result is not None:
        console.print(
            f"  [bold green]✔ Returned Value:[/bold green] [bold white]{result}[/bold white]\n"
        )


def render_failure_panel(
    suite_name: str,
    step_num: int,
    operation: str,
    arg: int | None,
    expected: int | bool,
    actual: int | bool | None,
    queue_dump: list[int],
) -> None:
    """Renders a detailed failure diagnostic diff panel."""
    diff_table = Table(show_header=True, header_style="bold red")
    diff_table.add_column("Dimension", style="bold")
    diff_table.add_column("Value / Details", style="yellow")

    diff_table.add_row("Failing Test Suite", suite_name)
    diff_table.add_row("Step Number", str(step_num))
    diff_table.add_row(
        "Operation Executed", f"{operation}({arg if arg is not None else ''})"
    )
    diff_table.add_row("Expected Output", str(expected))
    diff_table.add_row("Actual Return Value", str(actual))
    diff_table.add_row("Internal Queue Dump", str(queue_dump))

    console.print(
        Panel(
            diff_table,
            title=f"[bold red]❌ TEST FAILURE: Step {step_num} Failed[/bold red]",
            border_style="red",
        )
    )


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (STUDENT IMPLEMENTS LOGIC HERE)
# ============================================================================


class MyStack:
    """
    LeetCode #225: Implement Stack using Queues.
    Simulates LIFO behavior using standard queue FIFO primitives.
    """

    def __init__(self) -> None:
        """
        Initializes the stack object.
        Hint: Initialize a single queue using collections.deque().
        """
        self.stack_frm_q: deque[int] = deque()
        ## stack using the rotation of the prohibited queue to use the (pop) and (queue[-1]) ..
        self.curr_size: int = 0

    def push(self, x: int) -> None:
        """
        Pushes element x to the top of the stack.
        Hint (Single-Queue Rotation):
          1. Append x to the back of the queue: self.q.append(x)
          2. Rotate older elements to the back for len(self.q) - 1 times:
             self.q.append(self.q.popleft())
        """
        self.stack_frm_q.append(x)
        for x in range(self.curr_size):  ## (self.curr_size - 1) actual times !!
            _rot = self.stack_frm_q.popleft()
            self.stack_frm_q.append(_rot)
        self.curr_size += 1

    def pop(self) -> int:
        """
        Removes the element on the top of the stack and returns it.
        Because of cyclic rotation during push, top is always at front!
        """

        self.curr_size -= 1
        return self.stack_frm_q.popleft()

    def top(self) -> int:
        """
        Returns the element on the top of the stack without removing it.
        """

        return self.stack_frm_q[0]

    def empty(self) -> bool:
        """
        Returns true if the stack is empty, false otherwise.
        """
        return not bool(self.stack_frm_q)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================


def run_test_suite_1() -> bool:
    """Canonical LeetCode Sequence: push(1), push(2), top(), pop(), empty()."""
    console.print(
        "[bold yellow]─── Test Suite 1: Canonical LeetCode Sequence ───[/bold yellow]"
    )
    stack = MyStack()

    # Step 1: push(1)
    stack.push(1)

    # Step 2: push(2)
    stack.push(2)

    # Step 3: top() -> expected 2
    actual_top = stack.top()
    if actual_top != 2:
        render_failure_panel(
            "Canonical Sequence",
            3,
            "top",
            None,
            2,
            actual_top,
            list(getattr(stack, "q", getattr(stack, "queue", []))),
        )
        return False

    # Step 4: pop() -> expected 2
    actual_pop = stack.pop()
    if actual_pop != 2:
        render_failure_panel(
            "Canonical Sequence",
            4,
            "pop",
            None,
            2,
            actual_pop,
            list(getattr(stack, "q", getattr(stack, "queue", []))),
        )
        return False

    # Step 5: empty() -> expected False (element 1 still remains)
    actual_empty = stack.empty()
    if actual_empty is not False:
        render_failure_panel(
            "Canonical Sequence",
            5,
            "empty",
            None,
            False,
            actual_empty,
            list(getattr(stack, "q", getattr(stack, "queue", []))),
        )
        return False

    console.print("[bold green]✔ Suite 1 Passed Canonical Sequence![/bold green]\n")
    return True


def run_test_suite_2() -> bool:
    """Single Element Boundary Invariants: push(42), top(), pop(), empty()."""
    console.print(
        "[bold yellow]─── Test Suite 2: Single Element Lifecycle ───[/bold yellow]"
    )
    stack = MyStack()

    if stack.empty() is not True:
        render_failure_panel(
            "Single Element Lifecycle", 1, "empty", None, True, False, []
        )
        return False

    stack.push(42)
    if stack.top() != 42:
        render_failure_panel(
            "Single Element Lifecycle",
            2,
            "top",
            None,
            42,
            stack.top(),
            list(getattr(stack, "q", [])),
        )
        return False

    if stack.empty() is not False:
        render_failure_panel(
            "Single Element Lifecycle",
            3,
            "empty",
            None,
            False,
            True,
            list(getattr(stack, "q", [])),
        )
        return False

    if stack.pop() != 42:
        render_failure_panel(
            "Single Element Lifecycle",
            4,
            "pop",
            None,
            42,
            None,
            list(getattr(stack, "q", [])),
        )
        return False

    if stack.empty() is not True:
        render_failure_panel(
            "Single Element Lifecycle",
            5,
            "empty",
            None,
            True,
            False,
            list(getattr(stack, "q", [])),
        )
        return False

    console.print(
        "[bold green]✔ Suite 2 Passed Single Element Lifecycle![/bold green]\n"
    )
    return True


def run_test_suite_3() -> bool:
    """Deep LIFO Inversion: push 1..5, verify reverse order pop 5..1."""
    console.print(
        "[bold yellow]─── Test Suite 3: Deep Multi-Element LIFO Inversion ───[/bold yellow]"
    )
    stack = MyStack()
    elements = [10, 20, 30, 40, 50]

    for val in elements:
        stack.push(val)

    # Must pop in strictly reverse order: 50, 40, 30, 20, 10
    for step_idx, expected_val in enumerate(reversed(elements), start=1):
        actual_top = stack.top()
        if actual_top != expected_val:
            render_failure_panel(
                "Deep LIFO Inversion",
                step_idx * 2 - 1,
                "top",
                None,
                expected_val,
                actual_top,
                list(getattr(stack, "q", [])),
            )
            return False

        actual_pop = stack.pop()
        if actual_pop != expected_val:
            render_failure_panel(
                "Deep LIFO Inversion",
                step_idx * 2,
                "pop",
                None,
                expected_val,
                actual_pop,
                list(getattr(stack, "q", [])),
            )
            return False

    if stack.empty() is not True:
        render_failure_panel(
            "Deep LIFO Inversion",
            11,
            "empty",
            None,
            True,
            False,
            list(getattr(stack, "q", [])),
        )
        return False

    console.print(
        "[bold green]✔ Suite 3 Passed Multi-Element LIFO Inversion![/bold green]\n"
    )
    return True


def run_test_suite_4() -> bool:
    """Interleaved Push and Pop Operations."""
    console.print(
        "[bold yellow]─── Test Suite 4: Interleaved Push & Pop ───[/bold yellow]"
    )
    stack = MyStack()

    stack.push(1)
    stack.push(2)
    val = stack.pop()  # returns 2
    if val != 2:
        render_failure_panel(
            "Interleaved Push & Pop",
            1,
            "pop",
            None,
            2,
            val,
            list(getattr(stack, "q", [])),
        )
        return False

    stack.push(3)
    val = stack.pop()  # returns 3
    if val != 3:
        render_failure_panel(
            "Interleaved Push & Pop",
            2,
            "pop",
            None,
            3,
            val,
            list(getattr(stack, "q", [])),
        )
        return False

    stack.push(4)
    val = stack.top()  # returns 4
    if val != 4:
        render_failure_panel(
            "Interleaved Push & Pop",
            3,
            "top",
            None,
            4,
            val,
            list(getattr(stack, "q", [])),
        )
        return False

    val = stack.pop()  # returns 4
    if val != 4:
        render_failure_panel(
            "Interleaved Push & Pop",
            4,
            "pop",
            None,
            4,
            val,
            list(getattr(stack, "q", [])),
        )
        return False

    val = stack.pop()  # returns 1
    if val != 1:
        render_failure_panel(
            "Interleaved Push & Pop",
            5,
            "pop",
            None,
            1,
            val,
            list(getattr(stack, "q", [])),
        )
        return False

    if stack.empty() is not True:
        render_failure_panel(
            "Interleaved Push & Pop",
            6,
            "empty",
            None,
            True,
            False,
            list(getattr(stack, "q", [])),
        )
        return False

    console.print("[bold green]✔ Suite 4 Passed Interleaved Operations![/bold green]\n")
    return True


def main() -> None:
    """Interactive benchmark test runner."""
    console.print(
        Panel(
            "[bold cyan]LeetCode #225: Implement Stack using Queues — Interactive Benchmark[/bold cyan]\n"
            "[dim]Validates single-queue cyclic rotation, LIFO simulation, and queue-only primitive usage[/dim]",
            border_style="cyan",
        )
    )

    suites = [
        ("Canonical LeetCode Sequence", run_test_suite_1),
        ("Single Element Lifecycle", run_test_suite_2),
        ("Deep Multi-Element LIFO Inversion", run_test_suite_3),
        ("Interleaved Push & Pop", run_test_suite_4),
    ]

    all_passed = True
    summary_table = Table(
        title="Benchmark Test Suite Summary", show_header=True, header_style="bold blue"
    )
    summary_table.add_column("Suite #", justify="center", style="bold")
    summary_table.add_column("Test Suite Name", justify="left")
    summary_table.add_column("Status", justify="center")

    for idx, (name, runner) in enumerate(suites, start=1):
        passed = runner()
        if passed:
            summary_table.add_row(str(idx), name, "[bold green]PASS[/bold green]")
        else:
            summary_table.add_row(str(idx), name, "[bold red]FAIL[/bold red]")
            all_passed = False

    console.print(summary_table)

    if all_passed:
        console.print(
            "\n[bold green]============================================================[/bold green]"
        )
        console.print(
            "[bold green]🎉 ALL 4 BENCHMARK SUITES PASSED! READY FOR LEETCODE SUBMISSION! 🎉[/bold green]"
        )
        console.print(
            "[bold green]============================================================[/bold green]\n"
        )
    else:
        console.print(
            "\n[bold red]============================================================[/bold red]"
        )
        console.print(
            "[bold red]❌ SOME SUITES FAILED. PLEASE REVIEW THE FAILURE PANELS ABOVE. ❌[/bold red]"
        )
        console.print(
            "[bold red]============================================================[/bold red]\n"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
