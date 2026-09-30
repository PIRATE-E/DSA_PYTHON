"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #641: Design Circular Deque)
==============================================================================
Problem:
    Design your implementation of the circular double-ended queue (deque).

    Implement the MyCircularDeque class:
    * MyCircularDeque(int k): Initializes the deque with a maximum size of k.
    * boolean insertFront(int value): Adds an item at the front of Deque.
      Returns true if the operation is successful, or false otherwise.
    * boolean insertLast(int value): Adds an item at the rear of Deque.
      Returns true if the operation is successful, or false otherwise.
    * boolean deleteFront(): Deletes an item from the front of Deque.
      Returns true if the operation is successful, or false otherwise.
    * boolean deleteLast(): Deletes an item from the rear of Deque.
      Returns true if the operation is successful, or false otherwise.
    * int getFront(): Returns the front item from the Deque.
      Returns -1 if the deque is empty.
    * int getRear(): Returns the last item from Deque.
      Returns -1 if the deque is empty.
    * boolean isEmpty(): Returns true if the deque is empty, or false otherwise.
    * boolean isFull(): Returns true if the deque is full, or false otherwise.

Constraints:
    * 1 <= k <= 1000
    * 0 <= value <= 1000
    * At most 2000 calls will be made to insertFront, insertLast, deleteFront,
      deleteLast, getFront, getRear, isEmpty, isFull.

Complexity Targets:
    * Time Complexity:  O(1) for all 8 operations
    * Space Complexity: O(K) strictly bounded static array memory allocated once

Architectural Invariants & Guided Hints:
    Phase 1: Memory & State Variables
        - self.circular_queue = [0] * k
        - self.capacity = k
        - self.curr_size = 0
        - self.head = 0 (points to current front element)

    Phase 2: Bidirectional Modulo Arithmetic
        - isEmpty(): return self.curr_size == 0
        - isFull():  return self.curr_size == self.capacity
        - insertLast(val):
            write to index: (self.head + self.curr_size) % self.capacity
            increment: self.curr_size += 1
        - insertFront(val):
            step head backward: (self.head - 1 + self.capacity) % self.capacity
            write to index: self.head
            increment: self.curr_size += 1
        - deleteFront():
            advance head forward: (self.head + 1) % self.capacity
            decrement: self.curr_size -= 1
        - deleteLast():
            decrement: self.curr_size -= 1
        - getFront():
            return self.circular_queue[self.head] if curr_size > 0 else -1
        - getRear():
            rear_idx = (self.head + self.curr_size - 1) % self.capacity
            return self.circular_queue[rear_idx] if curr_size > 0 else -1
==============================================================================
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / IMPORTS
# ============================================================================
# (No custom node classes needed for array-based circular deque)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def _introspect_deque(deque_obj):
    """Safely extracts ring buffer state regardless of attribute naming conventions."""
    cap = getattr(deque_obj, "capacity", getattr(deque_obj, "k", 0))
    head = getattr(deque_obj, "head", 0)

    buf = getattr(
        deque_obj,
        "circular_queue",
        getattr(deque_obj, "queue", getattr(deque_obj, "buffer", [])),
    )
    if cap == 0 and buf:
        cap = len(buf)

    size = getattr(
        deque_obj,
        "curr_size",
        getattr(deque_obj, "count", getattr(deque_obj, "size", None)),
    )
    if size is None:
        size = sum(1 for x in buf if x is not None and x != 0)

    tail = getattr(deque_obj, "tail", None)
    if tail is None and size > 0 and cap > 0:
        tail = (head + size - 1) % cap

    return cap, head, tail, size, buf


def render_circular_deque_state(
    deque_obj, title: str = "Circular Deque Snapshot"
) -> None:
    """Renders an interactive Rich visual snapshot of the internal double-ended ring buffer."""
    cap, head, tail, size, buf = _introspect_deque(deque_obj)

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
            markers.append("[bold cyan]FRONT (Head)[/bold cyan]")
        if size > 0 and tail is not None and i == tail:
            markers.append("[bold magenta]REAR (Tail)[/bold magenta]")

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


def diagnose_deque_failure(op_name: str, arg, expected, actual, deque_obj) -> str:
    """Analyzes discrepancy and provides targeted invariant diagnostics for Deque."""
    cap, head, tail, size, buf = _introspect_deque(deque_obj)
    reasons = []

    if len(buf) > cap:
        reasons.append(
            f"⚠️ [bold red]Array Size Corruption:[/bold red] The internal list grew to {len(buf)} slots (exceeding capacity {cap}). "
            f"Assign in-place using index assignment: [green]{escape('self.circular_queue[idx] = value')}[/green]."
        )

    if op_name in ("getFront", "getRear"):
        if actual == head and expected != head:
            reasons.append(
                f"💡 [bold yellow]Index vs Value Confusion:[/bold yellow] You returned pointer index [cyan]{head}[/cyan] instead of [green]{escape('circular_queue[head]')}[/green]."
            )
        elif actual == tail and expected != tail:
            reasons.append(
                f"💡 [bold yellow]Index vs Value Confusion:[/bold yellow] You returned pointer index [cyan]{tail}[/cyan] instead of [green]{escape('circular_queue[tail]')}[/green]."
            )
        elif expected == -1 and actual == False:
            reasons.append(
                "💡 [bold yellow]Return Type Contract:[/bold yellow] Querying an empty deque must return [green]-1[/green], not [red]False[/red]."
            )

    if op_name in ("deleteFront", "deleteLast") and expected is True and actual is None:
        reasons.append(
            f"💡 [bold yellow]Missing Return Statement:[/bold yellow] [cyan]{op_name}()[/cyan] must [green]return True[/green] on successful deletion."
        )

    if op_name == "isEmpty" and expected != actual:
        reasons.append(
            f"💡 [bold yellow]Inverted Truthiness:[/bold yellow] [cyan]isEmpty()[/cyan] returned [red]{actual}[/red] when size was {size}. Ensure you return [green]self.curr_size == 0[/green]."
        )

    if op_name == "isFull" and expected != actual:
        reasons.append(
            f"💡 [bold yellow]Capacity Check:[/bold yellow] [cyan]isFull()[/cyan] returned [red]{actual}[/red] when size was {size}/{cap}."
        )

    if not reasons:
        reasons.append(
            f"💡 [bold yellow]Invariant Broken:[/bold yellow] Expected [green]{expected}[/green], but got [red]{actual}[/red]."
        )

    return "\n\n".join(reasons)


def execute_deque_test_suite(
    suite_id: int, title: str, description: str, capacity: int, operations: list
) -> bool:
    """Executes a complete deque test suite with step-by-step failure diagnostics."""
    console.print(
        f"\n[bold yellow]─── Test Suite {suite_id}: {title} (Capacity K={capacity}) ───[/bold yellow]"
    )
    console.print(f"[dim]{description}[/dim]")

    try:
        cd = MyCircularDeque(capacity)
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

        try:
            method = getattr(cd, op_name, None)
            if method is None:
                raise AttributeError(
                    f"Method '{op_name}' not implemented on MyCircularDeque"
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
                f"[bold red]Exception at Step {step_num}: {op_call_str}[/bold red]\n\n"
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
            render_circular_deque_state(cd, title=f"State at Step {step_num} Failure")
            return False

        if actual != expected:
            suite_passed = False
            diag = diagnose_deque_failure(op_name, arg, expected, actual, cd)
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
            render_circular_deque_state(
                cd, title=f"Internal State at Step {step_num} Failure"
            )
            return False

    console.print(
        f"[bold green]✔ Suite {suite_id} Passed All {len(operations)} Steps![/bold green]"
    )
    return True


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (IMPLEMENT YOUR SOLUTION HERE)
# ============================================================================
class MyCircularDeque:
    def __init__(self, k: int):
        """
        Initializes the deque with a maximum size of k.
        """
        self.circular_dequeue = [0] * k
        self.capacity = k

        self.head = 0
        self.tail = -1
        self.curr_size = 0

    def insertFront(self, value: int) -> bool:
        """
        Adds an item at the front of Deque. Returns true if successful.
        """
        if self.isFull():
            return False
        ## insertFront -> head
        ## create the space to add the item and move head onto it !!
        ## add capacity to wrap around the (-ve) index on to the valid indexes
        self.head = ((self.head - 1) + self.capacity) % self.capacity
        self.circular_dequeue[self.head] = value

        #
        self.curr_size += 1

        return True

    def insertLast(self, value: int) -> bool:
        """
        Adds an item at the rear of Deque. Returns true if successful.
        """
        if self.isFull():
            return False

        ## insertLast -> tail (normal queue operation)
        self.tail = (self.tail + 1) % self.capacity
        self.circular_dequeue[self.tail] = value
        #
        self.curr_size += 1

        return True

    def deleteFront(self) -> bool:
        """
        Deletes an item from the front of Deque. Returns true if successful.
        """
        # Front -> head
        # normal queue operation
        if self.isEmpty():
            return False

        self.head = (self.head + 1) % self.capacity
        self.curr_size -= 1
        return True

    def deleteLast(self) -> bool:
        """
        Deletes an item from the rear of Deque. Returns true if successful.
        """
        if self.isEmpty():
            return False
        # Last -> Tail
        ## move the tail inside towards 0 !!
        self.tail = (self.tail - 1) % self.capacity
        ## checking that why would we need to wrap the tail if we know that tail would always be move around with in the array
        self.curr_size -= 1

        return True

    def getFront(self) -> int:
        """
        Returns the front item from the Deque. If deque is empty, returns -1.
        """
        if self.isEmpty():
            return -1
        return self.circular_dequeue[self.head]

    def getRear(self) -> int:
        """
        Returns the last item from Deque. If deque is empty, returns -1.
        """
        if self.isEmpty():
            return -1
        return self.circular_dequeue[self.tail]

    def isEmpty(self) -> bool:
        """
        Returns true if the deque is empty, or false otherwise.
        """
        return not bool(self.curr_size)

    def isFull(self) -> bool:
        """
        Returns true if the deque is full, or false otherwise.
        """

        return bool(self.curr_size == self.capacity)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_benchmark():
    console.print(
        Panel.fit(
            "[bold cyan]LeetCode #641: Design Circular Deque — Interactive Benchmark[/bold cyan]\n"
            "[dim]Verifies bidirectional modulo wrapping, symmetric insertion/deletion, and empty/full invariants[/dim]",
            border_style="cyan",
        )
    )

    test_suites = [
        (
            1,
            "Canonical LeetCode Sequence",
            "Tests insertLast, insertFront, getRear, isFull, deleteLast, and getFront.",
            3,
            [
                ("insertLast", 1, True),
                ("insertLast", 2, True),
                ("insertFront", 3, True),  # Front wrap to slot 2!
                ("insertFront", 4, False),  # Full!
                ("getRear", None, 2),
                ("isFull", None, True),
                ("deleteLast", None, True),
                ("insertFront", 4, True),  # Replaces deleted slot
                ("getFront", None, 4),
            ],
        ),
        (
            2,
            "Boundary Underflow & Empty Guards",
            "Tests single-capacity (k=1) edge cases, empty returns -1, and bidirectional underflow.",
            1,
            [
                ("isEmpty", None, True),
                ("getFront", None, -1),
                ("getRear", None, -1),
                ("deleteFront", None, False),
                ("deleteLast", None, False),
                ("insertFront", 77, True),
                ("isFull", None, True),
                ("getFront", None, 77),
                ("getRear", None, 77),
                ("deleteLast", None, True),
                ("isEmpty", None, True),
            ],
        ),
        (
            3,
            "Pure Front-Only LIFO Stack Simulation",
            "Tests repeated insertFront and deleteFront to verify backward modulo consistency.",
            3,
            [
                ("insertFront", 10, True),
                ("insertFront", 20, True),
                ("insertFront", 30, True),
                ("getFront", None, 30),
                ("deleteFront", None, True),
                ("getFront", None, 20),
                ("deleteFront", None, True),
                ("getFront", None, 10),
            ],
        ),
        (
            4,
            "Alternating Bidirectional Ping-Pong",
            "Tests interweaving insertFront, insertLast, deleteFront, and deleteLast.",
            4,
            [
                ("insertFront", 1, True),
                ("insertLast", 2, True),
                ("insertFront", 3, True),
                ("insertLast", 4, True),
                ("isFull", None, True),
                ("getFront", None, 3),
                ("getRear", None, 4),
                ("deleteFront", None, True),
                ("deleteLast", None, True),
                ("getFront", None, 1),
                ("getRear", None, 2),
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
        passed = execute_deque_test_suite(suite_id, title, desc, cap, ops)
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
            "[bold green]🎉 ALL 4 DEQUE BENCHMARK SUITES PASSED! READY FOR LEETCODE SUBMISSION! 🎉[/bold green]"
        )
    else:
        console.print(
            "[bold red]❌ SOME TEST SUITES FAILED.[/bold red]\n"
            "[yellow]Review the diagnostic panels above to pinpoint the exact broken invariant and fix your code in Section 3![/yellow]"
        )
    console.print("=" * 60 + "\n")


if __name__ == "__main__":
    run_benchmark()
