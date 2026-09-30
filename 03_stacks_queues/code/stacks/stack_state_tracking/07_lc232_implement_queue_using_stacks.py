"""
Problem: LeetCode #232 - Implement Queue using Stacks
URL: https://leetcode.com/problems/implement-queue-using-stacks/
Difficulty: Easy
Category: Stacks & Queues (Topic 3)
Archetype: Archetype 4 (State Invariant Tracking / Dual-Stack FIFO Simulation)

Problem Statement:
Implement a first in first out (FIFO) queue using only two stacks. The implemented queue
should support all the functions of a normal queue (`push`, `peek`, `pop`, and `empty`).

Implement the `MyQueue` class:
- `void push(int x)`: Pushes element x to the back of the queue.
- `int pop()`: Removes the element from the front of the queue and returns it.
- `int peek()`: Returns the element at the front of the queue.
- `boolean empty()`: Returns true if the queue is empty, false otherwise.

Notes:
- You must use only standard operations of a stack -- which means only `push to top`,
  `peek/pop from top`, `size`, and `is empty` operations are valid.
- Depending on your language, the stack may not be supported natively. You may simulate
  a stack using a list or deque (double-ended queue) as long as you use only a stack's
  standard operations (i.e., `append()` and `pop()` from the right end).

Constraints:
- 1 <= x <= 100
- At most 100 calls will be made to `push`, `pop`, `peek`, and `empty`.
- All calls to `pop` and `peek` are valid (guaranteed non-empty when invoked).

Complexity Targets:
- Time: Amortized O(1) per operation (each element enters and leaves in_stack and out_stack at most once).
- Space: O(N) total auxiliary space to hold N elements.
"""

from operator import le
from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# No custom node classes required for array-backed dual stack simulation.


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def visualize_queue_state(
    queue_obj, operation_name: str, arg: Optional[int], return_val: Optional[any]
) -> None:
    """
    Renders an ASCII / Rich inspection table showing the internal state of both
    the input stack and the output stack alongside the logical FIFO view.
    """
    in_stk = getattr(queue_obj, "main_stack", getattr(queue_obj, "in_stack", []))
    out_stk = getattr(queue_obj, "queue_stack", getattr(queue_obj, "out_stack", []))

    # Logical FIFO view: bottom-to-top of out_stack (inverted), followed by bottom-to-top of in_stack
    logical_fifo = list(reversed(out_stk)) + list(in_stk)

    table = Table(
        title=f"Action: {operation_name}({arg if arg is not None else ''}) ➔ Return: {return_val}",
        border_style="cyan",
    )
    table.add_column("Component", style="bold yellow", justify="center")
    table.add_column("Internal State (Bottom ➔ Top)", style="green", justify="left")
    table.add_column("Count", style="magenta", justify="center")

    table.add_row("in_stack (LIFO Input Bay)", str(in_stk), str(len(in_stk)))
    table.add_row("out_stack (LIFO Output Bay)", str(out_stk), str(len(out_stk)))
    table.add_row(
        "Logical FIFO View (Front ➔ Back)", str(logical_fifo), str(len(logical_fifo))
    )

    console.print(table)


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class MyQueue:
    """
    Dual-Stack Queue implementation simulating FIFO semantics using LIFO stacks.

    ARCHITECTURAL DESIGN & INVARIANTS:
    ----------------------------------
    - Two stacks:
      1. `in_stack`: Acts as the intake bay (pushing new incoming items).
      2. `out_stack`: Acts as the dispensing bay (popping/peeking oldest items).

    - The Lazy Reversal Transfer Invariant:
      * When popping or peeking, if `out_stack` already contains elements, the oldest
        element is already sitting at `out_stack[-1]`. Do NOT touch `in_stack`!
      * Only when `out_stack` is COMPLETELY EMPTY do you spill all elements from
        `in_stack` into `out_stack` via a loop: `self.out_stack.append(self.in_stack.pop())`.
      * This reverses the order of elements, turning LIFO into FIFO!

    - Complexity:
      * Every element is pushed onto `in_stack` once, transferred to `out_stack` once,
        and popped from `out_stack` once.
      * 3 operations per element over N calls = 3N total operations / N = amortized O(1)!
    """

    def __init__(self):
        """
        Initialize the two stack data structures.
        """
        # HINT: Initialize self.in_stack and self.out_stack as empty lists
        self.main_stack: list[int] = []
        self.queue_stack: list[int] = []

    def push(self, x: int) -> None:
        """
        Pushes element x to the back of the queue.
        Always pushes to the intake bay (in_stack).
        """
        self.main_stack.append(x)

    def pop(self) -> int:
        """
        Removes the element from the front of the queue and returns it.
        Transfers from in_stack to out_stack ONLY if out_stack is empty.
        """
        if self.main_stack and not self.queue_stack:
            ## that means cold start pop !!
            while self.main_stack:
                self.queue_stack.append(self.main_stack.pop())
            # now pop from queue_stack !!
        return self.queue_stack.pop()

    def peek(self) -> int:
        """
        Get the front element without removing it.
        Transfers from in_stack to out_stack ONLY if out_stack is empty.
        """
        if self.main_stack and not self.queue_stack:
            while self.main_stack:
                self.queue_stack.append(self.main_stack.pop())

        return self.queue_stack[-1]

    def empty(self) -> bool:
        """
        Returns True if both in_stack AND out_stack are empty, False otherwise.
        """
        return bool(not self.main_stack and not self.queue_stack)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #232: Implement Queue using Stacks — Test Suite[/bold cyan]",
            border_style="blue",
        )
    )

    # Test Case 1: Standard LeetCode Example
    console.print("\n[bold yellow]─── Test Case 1: Standard Example ───[/bold yellow]")
    q1 = MyQueue()
    q1.push(1)
    visualize_queue_state(q1, "push", 1, None)
    q1.push(2)
    visualize_queue_state(q1, "push", 2, None)

    peek_val = q1.peek()
    visualize_queue_state(q1, "peek", None, peek_val)
    assert peek_val == 1, f"Expected peek=1, got {peek_val}"

    pop_val = q1.pop()
    visualize_queue_state(q1, "pop", None, pop_val)
    assert pop_val == 1, f"Expected pop=1, got {pop_val}"

    is_empty = q1.empty()
    visualize_queue_state(q1, "empty", None, is_empty)
    assert is_empty is False, f"Expected empty=False, got {is_empty}"

    console.print("[green]✔ Test Case 1 Passed![/green]")

    # Test Case 2: Interleaved Push and Pop (The Lazy Transfer Invariant Test)
    console.print(
        "\n[bold yellow]─── Test Case 2: Interleaved Operations (Lazy Invariant) ───[/bold yellow]"
    )
    q2 = MyQueue()
    q2.push(10)
    q2.push(20)
    visualize_queue_state(q2, "push", 20, None)

    p1 = q2.pop()
    visualize_queue_state(q2, "pop", None, p1)
    assert p1 == 10, f"Expected pop=10, got {p1}"

    # Push while out_stack still holds 20! Must NOT clobber out_stack
    q2.push(30)
    visualize_queue_state(q2, "push", 30, None)

    p2 = q2.pop()
    visualize_queue_state(q2, "pop", None, p2)
    assert p2 == 20, f"Expected pop=20, got {p2}"

    p3 = q2.pop()
    visualize_queue_state(q2, "pop", None, p3)
    assert p3 == 30, f"Expected pop=30, got {p3}"

    assert q2.empty() is True, "Expected queue to be empty after all pops"
    console.print("[green]✔ Test Case 2 Passed![/green]")

    # Test Case 3: Empty checking on empty queue
    console.print(
        "\n[bold yellow]─── Test Case 3: Empty Checking & Single Item ───[/bold yellow]"
    )
    q3 = MyQueue()
    assert q3.empty() is True, "Expected new queue to be empty"
    q3.push(99)
    assert q3.empty() is False, "Expected non-empty after push"
    assert q3.peek() == 99, "Expected peek=99"
    assert q3.pop() == 99, "Expected pop=99"
    assert q3.empty() is True, "Expected empty after pop"
    console.print("[green]✔ Test Case 3 Passed![/green]")

    # Test Case 4: Burst Operations
    console.print(
        "\n[bold yellow]─── Test Case 4: Sequential Burst Sequence ───[/bold yellow]"
    )
    q4 = MyQueue()
    for i in range(1, 6):
        q4.push(i)
    assert q4.peek() == 1
    for i in range(1, 6):
        popped = q4.pop()
        assert popped == i, f"Expected {i}, got {popped}"
    assert q4.empty() is True
    console.print("[green]✔ Test Case 4 Passed![/green]")

    console.print("\n[bold green]========================================[/bold green]")
    console.print("[bold green]🎉 ALL 4 BENCHMARK TEST CASES PASSED! 🎉[/bold green]")
    console.print("[bold green]========================================[/bold green]")


if __name__ == "__main__":
    run_benchmark()
