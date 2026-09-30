"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #622: Design Circular Queue)
==============================================================================
Problem:
    Design your implementation of the circular queue. The circular queue is a
    linear data structure in which the operations are performed based on FIFO
    (First In First Out) principle, and the last position is connected back to
    the first position to make a circle. It is also called "Ring Buffer".

    One of the benefits of the circular queue is that we can make use of the
    spaces in front of the queue. In a normal queue, once the queue becomes full,
    we cannot insert the next element even if there is a space in front of the
    queue. But using the circular queue, we can use the space to store new values.

    Implement the MyCircularQueue class:
    * MyCircularQueue(k): Initializes the object with the size of the queue to be k.
    * int Front(): Gets the front item from the queue. If the queue is empty, return -1.
    * int Rear(): Gets the last item from the queue. If the queue is empty, return -1.
    * boolean enQueue(int value): Inserts an element into the circular queue.
      Return true if the operation is successful.
    * boolean deQueue(): Deletes an element from the circular queue.
      Return true if the operation is successful.
    * boolean isEmpty(): Checks whether the circular queue is empty or not.
    * boolean isFull(): Checks whether the circular queue is full or not.

Constraints:
    * 1 <= k <= 1000
    * 0 <= value <= 1000
    * At most 3000 calls will be made to enQueue, deQueue, Front, Rear, isEmpty, and isFull.

Complexity Target:
    * Time Complexity:  O(1) for every single operation
    * Space Complexity: O(K) strictly bounded array memory allocated once at initialization

Architectural Pseudocode & Guided Hints:
    Phase 1: Memory & State Variables
        - Initialize fixed array: self.queue = [0] * k
        - Head pointer: self.head = 0 (points to the current front item)
        - Count tracker: self.count = 0 (tracks how many items currently occupy the buffer)
        - Capacity limit: self.capacity = k

    Phase 2: Modulo Arithmetic Invariants
        - isEmpty(): return self.count == 0
        - isFull():  return self.count == self.capacity
        - enQueue(value):
            if self.isFull(): return False
            insert_idx = (self.head + self.count) % self.capacity
            self.queue[insert_idx] = value
            self.count += 1
            return True
        - deQueue():
            if self.isEmpty(): return False
            self.head = (self.head + 1) % self.capacity
            self.count -= 1
            return True
        - Front():
            if self.isEmpty(): return -1
            return self.queue[self.head]
        - Rear():
            if self.isEmpty(): return -1
            rear_idx = (self.head + self.count - 1) % self.capacity
            return self.queue[rear_idx]
==============================================================================
"""

from typing import List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / IMPORTS
# ============================================================================
# (No custom node classes needed for array-based circular queue)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def _introspect_queue(queue_obj):
    """Safely extracts ring buffer state regardless of attribute naming conventions."""
    cap = getattr(queue_obj, "capacity", getattr(queue_obj, "k", 0))
    head = getattr(queue_obj, "head", 0)

    # Extract internal buffer
    buf = getattr(
        queue_obj,
        "circular_queue",
        getattr(queue_obj, "queue", getattr(queue_obj, "buffer", [])),
    )
    if cap == 0 and buf:
        cap = len(buf)

    # Extract size / count
    size = getattr(
        queue_obj,
        "curr_size",
        getattr(queue_obj, "count", getattr(queue_obj, "size", None)),
    )
    if size is None:
        size = sum(1 for x in buf if x is not None and x != 0)

    # Extract tail
    tail = getattr(queue_obj, "tail", None)
    if tail is None and size > 0 and cap > 0:
        tail = (head + size - 1) % cap

    return cap, head, tail, size, buf


def render_circular_queue_state(queue_obj, title: str = "Ring Buffer Snapshot") -> None:
    """Renders an interactive Rich visual snapshot of the internal ring buffer memory."""
    cap, head, tail, size, buf = _introspect_queue(queue_obj)

    table = Table(
        title=f"[bold cyan]🔍 {title}[/bold cyan]",
        header_style="bold magenta",
        show_lines=True,
    )
    table.add_column("Slot Index", justify="center", style="dim", width=12)
    table.add_column("Value Stored", justify="center", style="bold yellow", width=14)
    table.add_column("Active Markers", justify="center", style="bold green", width=22)
    table.add_column("Physical State", justify="center", width=16)

    for i in range(cap):
        val_str = str(buf[i]) if i < len(buf) else "[dim]--[/dim]"
        markers = []
        if size > 0 and i == head:
            markers.append("[bold cyan]HEAD (Front)[/bold cyan]")
        if size > 0 and tail is not None and i == tail:
            markers.append("[bold magenta]TAIL (Rear)[/bold magenta]")

        is_active = False
        if size > 0:
            if tail is not None and head <= tail:
                is_active = head <= i <= tail
            elif tail is not None:
                is_active = i >= head or i <= tail
            else:
                is_active = head <= i < head + size

        status_str = (
            "[green]Occupied[/green]"
            if is_active and size > 0
            else "[dim]Empty / Stale[/dim]"
        )
        table.add_row(
            f"Index {i}",
            val_str,
            " | ".join(markers) if markers else "[dim]--[/dim]",
            status_str,
        )

    console.print(table)
    console.print(
        f"[dim]Capacity: {cap} | Active Size: {size}/{cap} | Head: {head} | Tail: {tail} | List Length: {len(buf)}[/dim]\n"
    )


def diagnose_failure(op_name: str, arg, expected, actual, queue_obj) -> str:
    """Analyzes the discrepancy and provides targeted invariant diagnostics."""
    cap, head, tail, size, buf = _introspect_queue(queue_obj)
    reasons = []

    # Check 1: Did list.insert() or list.append() corrupt pre-allocated memory?
    if len(buf) > cap:
        reasons.append(
            f"⚠️ [bold red]Array Size Corruption:[/bold red] The internal array length grew to {len(buf)} (exceeding capacity {cap}). "
            f"Did you call [yellow].insert()[/yellow] or [yellow].append()[/yellow]? In a pre-allocated array, you must assign directly: "
            f"[green]{escape('self.circular_queue[self.tail] = value')}[/green]."
        )

    # Check 2: Returned index instead of stored value
    if op_name in ("Front", "Rear"):
        if op_name == "Front" and actual == head and expected != head:
            reasons.append(
                f"💡 [bold yellow]Index vs Value Confusion:[/bold yellow] You returned [cyan]self.head ({head})[/cyan] directly. "
                f"You should return the value stored at that index: [green]{escape('self.circular_queue[self.head]')}[/green]."
            )
        elif op_name == "Rear" and actual == tail and expected != tail:
            reasons.append(
                f"💡 [bold yellow]Index vs Value Confusion:[/bold yellow] You returned [cyan]self.tail ({tail})[/cyan] directly. "
                f"You should return the value stored at that index: [green]{escape('self.circular_queue[self.tail]')}[/green]."
            )
        elif expected == -1 and actual == False:
            reasons.append(
                "💡 [bold yellow]Return Type Contract:[/bold yellow] Problem spec requires returning [green]-1[/green] when empty, but your method returned [red]False[/red]."
            )

    # Check 3: deQueue forgot return True
    if op_name == "deQueue" and expected == True and actual is None:
        reasons.append(
            "💡 [bold yellow]Missing Return Statement:[/bold yellow] [cyan]deQueue()[/cyan] must [green]return True[/green] on successful deletion."
        )

    # Check 4: isEmpty logic inverted
    if op_name == "isEmpty":
        if expected != actual:
            reasons.append(
                f"💡 [bold yellow]Inverted Truthiness:[/bold yellow] [cyan]isEmpty()[/cyan] returned [red]{actual}[/red] when size was {size}. "
                f"Ensure you return [green]self.curr_size == 0[/green] (or [green]not self.curr_size[/green])."
            )

    # Check 5: isFull logic
    if op_name == "isFull":
        if expected != actual:
            reasons.append(
                f"💡 [bold yellow]Capacity Check:[/bold yellow] [cyan]isFull()[/cyan] returned [red]{actual}[/red] when size was {size}/{cap}. "
                f"Ensure you return [green]self.curr_size == self.capacity[/green]."
            )

    if not reasons:
        reasons.append(
            f"💡 [bold yellow]State Invariant Broken:[/bold yellow] Expected return value [green]{expected}[/green], but got [red]{actual}[/red]."
        )

    return "\n\n".join(reasons)


def execute_test_suite(
    suite_id: int, title: str, description: str, capacity: int, operations: list
) -> bool:
    """Executes a complete test suite with step-by-step failure diagnostics without crashing."""
    console.print(
        f"\n[bold yellow]─── Test Suite {suite_id}: {title} (Capacity K={capacity}) ───[/bold yellow]"
    )
    console.print(f"[dim]{description}[/dim]")

    try:
        cq = MyCircularQueue(capacity)
    except Exception as e:
        console.print(
            Panel(
                f"[bold red]Initialization Crashed:[/bold red] {e}",
                title=f"[red]❌ Suite {suite_id} Init Failed[/red]",
                border_style="red",
            )
        )
        return False

    suite_passed = True
    for step_num, op_tuple in enumerate(operations, 1):
        op_name = op_tuple[0]
        arg = op_tuple[1] if len(op_tuple) > 2 else None
        expected = op_tuple[-1]

        # Call method safely
        try:
            method = getattr(cq, op_name, None)
            if method is None:
                raise AttributeError(
                    f"Method '{op_name}' not implemented on MyCircularQueue"
                )

            if arg is not None:
                actual = method(arg)
                op_call_str = f"{op_name}({arg})"
            else:
                actual = method()
                op_call_str = f"{op_name}()"
        except Exception as e:
            suite_passed = False
            panel_content = (
                f"[bold red]Exception Raised at Step {step_num}: {op_call_str}[/bold red]\n\n"
                f"[red]Error:[/red] {e}\n\n"
                f"[dim]Expected Result:[/dim] [green]{expected}[/green]"
            )
            console.print(
                Panel(
                    panel_content,
                    title=f"[red]❌ Step {step_num} Runtime Error[/red]",
                    border_style="red",
                )
            )
            render_circular_queue_state(cq, title=f"State at Step {step_num} Failure")
            return False

        if actual != expected:
            suite_passed = False
            diag = diagnose_failure(op_name, arg, expected, actual, cq)
            panel_content = (
                f"[bold red]Failure at Step {step_num}:[/bold red] [yellow]{op_call_str}[/yellow]\n\n"
                f"• [bold]Expected Output:[/bold] [green]{expected}[/green]\n"
                f"• [bold]Actual Output:[/bold]   [red]{actual}[/red]\n\n"
                f"{diag}"
            )
            console.print(
                Panel(
                    panel_content,
                    title=f"[red]❌ Step {step_num} Invariant Broken[/red]",
                    border_style="red",
                )
            )
            render_circular_queue_state(
                cq, title=f"Internal State at Step {step_num} Failure"
            )
            return False

    console.print(
        f"[bold green]✔ Suite {suite_id} Passed All {len(operations)} Steps![/bold green]"
    )
    return True


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class MyCircularQueue:
    def __init__(self, k: int):
        """
        Initializes the object with the size of the queue to be k.
        """

        self.capacity = k
        self.circular_queue: list[int] = [0] * k

        self.head = 0  ## evictor !!
        self.tail = -1  ## insertor
        self.curr_size = 0

    def enQueue(self, value: int) -> bool:
        """
        Inserts an element into the circular queue.
        Returns True if the operation is successful.
        """
        if self.curr_size == self.capacity:
            return False

        self.tail = (self.tail + 1) % self.capacity
        self.circular_queue[self.tail] = value
        self.curr_size += 1
        return True

    def deQueue(self) -> bool:
        """
        Deletes an element from the circular queue.
        Returns True if the operation is successful.
        """

        if not self.curr_size:
            return False

        self.head = (self.head + 1) % self.capacity
        self.curr_size -= 1
        return True

    def Front(self) -> int:
        """
        Gets the front item from the queue. If queue is empty, returns -1.
        """

        if not self.curr_size:
            return -1
        return self.circular_queue[self.head]

    def Rear(self) -> int:
        """
        Gets the last item from the queue. If queue is empty, returns -1.
        """

        if not self.curr_size:
            return -1

        return self.circular_queue[self.tail]

    def isEmpty(self) -> bool:
        """
        Checks whether the circular queue is empty or not.
        """
        return not bool(self.curr_size)

    def isFull(self) -> bool:
        """
        Checks whether the circular queue is full or not.
        """
        return self.curr_size == self.capacity


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #622: Design Circular Queue — Interactive Benchmark[/bold cyan]\n"
            "[dim]Verifies O(1) operations, modulo pointer wrapping, and empty/full state disambiguation[/dim]",
            border_style="cyan",
        )
    )

    test_suites = [
        (
            1,
            "Canonical LeetCode Sequence",
            "Tests standard enqueue, capacity rejection on full, dequeue, circular wrap, and rear query.",
            3,
            [
                ("enQueue", 1, True),
                ("enQueue", 2, True),
                ("enQueue", 3, True),
                ("enQueue", 4, False),  # Full!
                ("Rear", None, 3),
                ("isFull", None, True),
                ("deQueue", None, True),
                ("enQueue", 4, True),  # Wraps around to slot 0!
                ("Rear", None, 4),
            ],
        ),
        (
            2,
            "Boundary Underflow & Empty Guards",
            "Tests single-capacity (k=1) edge cases, empty returns -1, and underflow rejection.",
            1,
            [
                ("isEmpty", None, True),
                ("Front", None, -1),
                ("Rear", None, -1),
                ("deQueue", None, False),  # Underflow guard
                ("enQueue", 42, True),
                ("isEmpty", None, False),
                ("isFull", None, True),
                ("enQueue", 99, False),  # Overflow guard
                ("Front", None, 42),
                ("Rear", None, 42),
                ("deQueue", None, True),
                ("isEmpty", None, True),
            ],
        ),
        (
            3,
            "Continuous Circular Wrap Around",
            "Tests multi-lap modulo pointer wrapping across capacity boundary (k=2).",
            2,
            [
                ("enQueue", 10, True),
                ("enQueue", 20, True),
                ("deQueue", None, True),  # Head advances to 1
                ("enQueue", 30, True),  # Wraps to 0
                ("deQueue", None, True),  # Head advances to 0
                ("enQueue", 40, True),  # Tail advances to 1
                ("Front", None, 30),
                ("Rear", None, 40),
            ],
        ),
        (
            4,
            "Rapid Alternating Enqueue / Dequeue (Ping-Pong)",
            "Tests single-item sliding across the ring buffer with capacity k=3.",
            3,
            [
                ("enQueue", 100, True),
                ("deQueue", None, True),
                ("enQueue", 200, True),
                ("deQueue", None, True),
                ("enQueue", 300, True),
                ("Front", None, 300),
                ("Rear", None, 300),
                ("deQueue", None, True),
                ("isEmpty", None, True),
            ],
        ),
    ]

    results_table = Table(
        title="Benchmark Test Suite Summary",
        header_style="bold cyan",
        show_lines=True,
    )
    results_table.add_column("Suite #", justify="center", style="bold", width=8)
    results_table.add_column("Test Suite Name", justify="left", width=38)
    results_table.add_column("Status", justify="center", width=14)

    all_passed = True
    for suite_id, title, desc, cap, ops in test_suites:
        passed = execute_test_suite(suite_id, title, desc, cap, ops)
        status_str = (
            "[bold green]PASS[/bold green]" if passed else "[bold red]FAIL[/bold red]"
        )
        results_table.add_row(str(suite_id), title, status_str)
        if not passed:
            all_passed = False

    console.print("\n")
    console.print(results_table)

    console.print("\n" + "=" * 60)
    if all_passed:
        console.print(
            "[bold green]🎉 ALL 4 BENCHMARK SUITES PASSED! READY FOR LEETCODE SUBMISSION! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST SUITES FAILED.[/bold red]\n"
            "[yellow]Review the diagnostic panels above to pinpoint the exact broken invariant and fix your code in Section 3![/yellow]"
        )
    console.print("=" * 60 + "\n")


if __name__ == "__main__":
    run_benchmark()
