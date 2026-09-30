"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #933: Number of Recent Calls)
==============================================================================
Problem:
    You have a RecentCounter class which counts the number of recent requests
    within a certain time frame.

    Implement the RecentCounter class:
    * RecentCounter(): Initializes the counter with zero recent requests.
    * int ping(int t): Adds a new request at time t, where t represents some
      time in milliseconds, and returns the number of requests that has
      happened in the past 3000 milliseconds (including the new request).
      Specifically, return the number of requests that have happened in the
      inclusive range [t - 3000, t].

    It is guaranteed that every call to ping uses a strictly larger value of
    t than the previous call (strictly monotonic increasing timestamps).

Constraints:
    * 1 <= t <= 10^9
    * Each test case will call ping with strictly increasing values of t.
    * At most 10^4 calls will be made to ping.

Complexity Targets:
    * Time Complexity:  Amortized O(1) per ping() call
    * Space Complexity: O(W) memory where W is the maximum number of requests
                        in any 3000ms window (bounded by min(N, 3001))

Architectural Invariants & Guided Hints:
    Phase 1: Memory Selection
        - Do NOT use Python list with pop(0)! It causes an O(N) memory shift disaster.
        - Use collections.deque which provides true O(1) append() and popleft().

    Phase 2: Monotonic Time & Sliding Window Eviction
        - At timestamp t, valid range is [t - 3000, t].
        - Push the new timestamp t to the back (tail) of the deque.
        - While the deque is not empty and the front (oldest) timestamp is
          strictly less than (t - 3000), evict it from the front:
              self.records.popleft()
        - Return the number of remaining elements: len(self.records).
==============================================================================
"""

from operator import le
import sys
from collections import deque
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS (DO NOT MODIFY)
# ============================================================================
# (No custom node classes needed for this archetype; standard deque is used)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================


def visualize_recent_counter_state(
    operation_name: str,
    t_val: int,
    window_min: int,
    evicted: list[int],
    current_deque: list[int],
    result: int,
) -> None:
    """
    Renders an ASCII diagram and state table showing the sliding window,
    evicted timestamps, and active requests inside the deque.
    """
    console.print(f"\n[bold cyan]▶ Operation: {operation_name}(t={t_val})[/bold cyan]")
    console.print(
        f"  [yellow]Active Valid Window:[/yellow] [[bold green]{window_min}[/bold green], [bold green]{t_val}[/bold green]] (inclusive delta 3000ms)"
    )

    if evicted:
        console.print(
            f"  [bold red]⚡ Evicted Expired Elements (< {window_min}):[/bold red] {evicted}"
        )
    else:
        console.print(f"  [dim]No elements expired during this call.[/dim]")

    table = Table(
        title="RecentCounter Internal Deque State",
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("Slot / Index", justify="center", style="dim")
    table.add_column("Timestamp (ms)", justify="center")
    table.add_column("Status In Window", justify="center")

    if not current_deque:
        table.add_row("--", "-- (Empty Queue)", "0 Active")
    else:
        for idx, item in enumerate(current_deque):
            pos_label = (
                "Front (Oldest)"
                if idx == 0
                else ("Tail (Latest)" if idx == len(current_deque) - 1 else "Active")
            )
            table.add_row(str(idx), str(item), f"[green]VALID ({pos_label})[/green]")

    console.print(table)
    console.print(
        f"  [bold green]✔ Result Count (Active in Window):[/bold green] [bold white]{result}[/bold white]\n"
    )


def render_failure_panel(
    suite_name: str,
    step_num: int,
    operation: str,
    arg: int,
    expected: int,
    actual: int,
    deque_snapshot: list[int],
) -> None:
    """Renders a detailed failure diagnostic diff panel."""
    diff_table = Table(show_header=True, header_style="bold red")
    diff_table.add_column("Dimension", style="bold")
    diff_table.add_column("Value / Details", style="yellow")

    diff_table.add_row("Failing Test Suite", suite_name)
    diff_table.add_row("Step Number", str(step_num))
    diff_table.add_row("Operation Executed", f"{operation}({arg})")
    diff_table.add_row("Expected Output", str(expected))
    diff_table.add_row("Actual Return Value", str(actual))
    diff_table.add_row("Internal Deque Dump", str(deque_snapshot))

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

from collections import deque


class RecentCounter:
    """
    LeetCode #933: Number of Recent Calls.
    Maintains a sliding 3000ms time window queue using FIFO mechanics.
    """

    def __init__(self) -> None:
        """
        Initializes the counter with zero recent requests.
        Hint: Initialize an empty double-ended queue (collections.deque).
        """
        self.start_bar = 3_000
        self.ping_dequeue: deque[int] = deque()

    def ping(self, t: int) -> int:
        """
        Adds a new request at timestamp t (in milliseconds) and returns the number
        of requests that occurred in the inclusive time window [t - 3000, t].

        Guaranteed: t is strictly increasing across consecutive calls.
        """
        evict_law = t - self.start_bar
        print(
            f"****deque==={self.ping_dequeue} ****t==={t} **** evict_law==={evict_law}"
        )

        if len(self.ping_dequeue):
            ## evict check !!
            while self.ping_dequeue:
                if self.ping_dequeue[0] < evict_law:
                    _evict_left = self.ping_dequeue.popleft()
                    print(f"****evicted {_evict_left} ****t={t}")
                else:
                    break
        self.ping_dequeue.append(t)
        print(f"deque==={self.ping_dequeue}")
        return len(self.ping_dequeue)


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================


def run_test_suite_1() -> bool:
    """Canonical LeetCode Example Sequence: ping(1), ping(100), ping(3001), ping(3002)."""
    console.print(
        "[bold yellow]─── Test Suite 1: Canonical LeetCode Sequence ───[/bold yellow]"
    )
    counter = RecentCounter()
    steps = [
        (1, 1),  # window: [-2999, 1] -> [1] -> len=1
        (100, 2),  # window: [-2900, 100] -> [1, 100] -> len=2
        (3001, 3),  # window: [1, 3001] -> [1, 100, 3001] -> len=3 (1 is inclusive!)
        (3002, 3),  # window: [2, 3002] -> evicts 1 -> [100, 3001, 3002] -> len=3
    ]

    for step_idx, (t_val, expected) in enumerate(steps, start=1):
        try:
            actual = counter.ping(t_val)
        except Exception as e:
            console.print(
                f"[bold red]Exception at step {step_idx} (ping({t_val})): {e}[/bold red]"
            )
            return False

        if actual != expected:
            snapshot = list(getattr(counter, "records", getattr(counter, "q", [])))
            render_failure_panel(
                "Canonical Sequence",
                step_idx,
                "ping",
                t_val,
                expected,
                actual,
                snapshot,
            )
            return False

    console.print("[bold green]✔ Suite 1 Passed All 4 Steps![/bold green]\n")
    return True


def run_test_suite_2() -> bool:
    """Exact Boundary Invariant Check ([t - 3000, t] inclusive vs exclusive)."""
    console.print(
        "[bold yellow]─── Test Suite 2: Exact Window Boundary Invariants ───[/bold yellow]"
    )
    counter = RecentCounter()
    steps = [
        (1000, 1),  # window: [-2000, 1000] -> [1000] -> len=1
        (
            4000,
            2,
        ),  # window: [1000, 4000]  -> 1000 == 4000-3000 (INCLUSIVE!) -> [1000, 4000] -> len=2
        (
            4001,
            2,
        ),  # window: [1001, 4001]  -> 1000 < 1001 (EVICT 1000) -> [4000, 4001] -> len=2
    ]

    for step_idx, (t_val, expected) in enumerate(steps, start=1):
        try:
            actual = counter.ping(t_val)
        except Exception as e:
            console.print(
                f"[bold red]Exception at step {step_idx} (ping({t_val})): {e}[/bold red]"
            )
            return False

        if actual != expected:
            snapshot = list(getattr(counter, "records", getattr(counter, "q", [])))
            render_failure_panel(
                "Exact Window Boundary",
                step_idx,
                "ping",
                t_val,
                expected,
                actual,
                snapshot,
            )
            return False

    console.print("[bold green]✔ Suite 2 Passed All 3 Steps![/bold green]\n")
    return True


def run_test_suite_3() -> bool:
    """Massive Time Gap / Complete Buffer Flush."""
    console.print(
        "[bold yellow]─── Test Suite 3: Complete Buffer Flush (Massive Gap) ───[/bold yellow]"
    )
    counter = RecentCounter()
    steps = [
        (10, 1),
        (20, 2),
        (30, 3),
        (
            100000,
            1,
        ),  # Gap > 3000ms -> evicts 10, 20, 30 completely -> [100000] -> len=1
    ]

    for step_idx, (t_val, expected) in enumerate(steps, start=1):
        try:
            actual = counter.ping(t_val)
        except Exception as e:
            console.print(
                f"[bold red]Exception at step {step_idx} (ping({t_val})): {e}[/bold red]"
            )
            return False

        if actual != expected:
            snapshot = list(getattr(counter, "records", getattr(counter, "q", [])))
            render_failure_panel(
                "Complete Buffer Flush",
                step_idx,
                "ping",
                t_val,
                expected,
                actual,
                snapshot,
            )
            return False

    console.print("[bold green]✔ Suite 3 Passed All 4 Steps![/bold green]\n")
    return True


def run_test_suite_4() -> bool:
    """Rapid High-Frequency Burst (Multiple Pings in Compact Time Frame)."""
    console.print(
        "[bold yellow]─── Test Suite 4: Rapid High-Frequency Burst ───[/bold yellow]"
    )
    counter = RecentCounter()
    # 10 rapid calls spaced by 10ms: timestamps 10, 20, ..., 100
    for i in range(1, 11):
        t_val = i * 10
        expected = i
        try:
            actual = counter.ping(t_val)
        except Exception as e:
            console.print(
                f"[bold red]Exception during burst ping({t_val}): {e}[/bold red]"
            )
            return False

        if actual != expected:
            snapshot = list(getattr(counter, "records", getattr(counter, "q", [])))
            render_failure_panel(
                "High-Frequency Burst", i, "ping", t_val, expected, actual, snapshot
            )
            return False

    # Jump to 3050ms -> window is [50, 3050] -> evicts 10, 20, 30, 40 (4 elements)
    # Remaining active: 50, 60, 70, 80, 90, 100 + 3050 = 7 elements
    t_val = 3050
    expected = 7
    try:
        actual = counter.ping(t_val)
    except Exception as e:
        console.print(f"[bold red]Exception at post-burst jump: {e}[/bold red]")
        return False

    if actual != expected:
        snapshot = list(getattr(counter, "records", getattr(counter, "q", [])))
        render_failure_panel(
            "High-Frequency Burst Jump", 11, "ping", t_val, expected, actual, snapshot
        )
        return False

    console.print("[bold green]✔ Suite 4 Passed All 11 Burst Steps![/bold green]\n")
    return True


def main() -> None:
    """Interactive benchmark test runner."""
    console.print(
        Panel(
            "[bold cyan]LeetCode #933: Number of Recent Calls — Interactive Benchmark[/bold cyan]\n"
            "[dim]Validates sliding window queue expiration, inclusive boundary handling, and amortized O(1) performance[/dim]",
            border_style="cyan",
        )
    )

    suites = [
        ("Canonical LeetCode Sequence", run_test_suite_1),
        ("Exact Window Boundary Invariants", run_test_suite_2),
        ("Complete Buffer Flush", run_test_suite_3),
        ("Rapid High-Frequency Burst", run_test_suite_4),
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
