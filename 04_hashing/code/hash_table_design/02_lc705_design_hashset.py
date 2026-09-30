"""
==============================================================================
LEETCODE #705: DESIGN HASHSET (Separate Chaining Architecture)
==============================================================================
Problem Statement:
    Design a HashSet without using any built-in hash table libraries.
    
    Implement MyHashSet class:
    - void add(key): Inserts the value key into the HashSet. If key already exists,
      it must NOT insert a duplicate (strictly idempotent).
    - bool contains(key): Returns whether the value key exists in the HashSet.
    - void remove(key): Removes the value key in the HashSet. If key does not
      exist in the HashSet, do nothing.

Constraints:
    - 0 <= key <= 10^6
    - At most 10^4 calls will be made to add, remove, and contains.

Complexity Targets:
    - Time Complexity:
        * Average Case: O(1) for add(), remove(), contains() under uniform distribution.
        * Worst Case:   O(N) if all keys hash to the same bucket (catastrophic collision).
    - Space Complexity:
        * O(K + N) where K is capacity (table slots) and N is the number of unique stored keys.

Architectural Guidance:
    - HashSet differs from HashMap: it stores only raw keys, not key-value pairs.
    - Idempotence: If key already exists, add(key) is a silent no-op.
    - Capacity: Use a prime number (e.g., 1009) to minimize cluster collisions under modulo.
==============================================================================
"""

import random
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / BARE STRUCTURES (DO NOT MODIFY)
# ============================================================================
class BucketNode:
    """Bare singly linked list node for hash set collision chains."""

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.next: BucketNode | None = None

    def __repr__(self) -> str:
        return f"BucketNode({self.key})"


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def _extract_bucket_keys(bucket) -> list[int]:
    """Helper to safely extract keys from raw lists, iterables, or custom linked lists."""
    if bucket is None:
        return []
    if isinstance(bucket, (list, tuple, set)):
        return list(bucket)
    try:
        return list(bucket)
    except TypeError:
        pass

    # Linked list traversal fallback
    keys = []
    curr = getattr(bucket, "dummy_head", getattr(bucket, "head", bucket))
    if hasattr(curr, "next"):
        curr = curr.next
    tail_sentinel = getattr(bucket, "dummy_tail", getattr(bucket, "dumm_tail", None))
    while curr and curr is not tail_sentinel:
        if hasattr(curr, "key"):
            keys.append(curr.key)
        curr = getattr(curr, "next", None)
    return keys


def _introspect_hashset(set_obj):
    """Safely extracts hashset capacity and bucket collection regardless of naming conventions."""
    cap = getattr(
        set_obj, "cap", getattr(set_obj, "capacity", getattr(set_obj, "size", 0))
    )
    buckets = getattr(
        set_obj,
        "buckets",
        getattr(set_obj, "table", getattr(set_obj, "data", getattr(set_obj, "hashtable", []))),
    )
    if cap == 0 and buckets:
        cap = len(buckets)
    return cap, buckets


def visualize_hashset(set_obj, title: str = "HashSet State"):
    """Renders a visual Rich table showing non-empty buckets, collision chains, and load factor."""
    cap, raw_buckets = _introspect_hashset(set_obj)
    if not raw_buckets:
        console.print("[dim italic]HashSet is empty or uninitialized.[/dim italic]")
        return

    total_keys = 0
    max_chain = 0
    non_empty_count = 0

    table = Table(title=title, title_style="bold magenta", border_style="cyan")
    table.add_column("Bucket #", justify="center", style="bold yellow", width=12)
    table.add_column("Bucket Size", justify="center", style="bold cyan", width=14)
    table.add_column("Keys in Bucket", justify="left", style="green")

    for idx, raw_bucket in enumerate(raw_buckets):
        keys = _extract_bucket_keys(raw_bucket)
        if keys:
            non_empty_count += 1
            chain_len = len(keys)
            total_keys += chain_len
            max_chain = max(max_chain, chain_len)

            chain_str = " ──► ".join(f"[bold white]\\[Key: {k}][/bold white]" for k in keys)
            table.add_row(f"Slot {idx}", str(chain_len), chain_str)

    load_factor = total_keys / cap if cap > 0 else 0.0

    summary_panel = Panel(
        f"[bold cyan]Capacity (K):[/bold cyan] {cap} (Prime)  |  "
        f"[bold cyan]Total Keys (N):[/bold cyan] {total_keys}  |  "
        f"[bold cyan]Active Buckets:[/bold cyan] {non_empty_count}  |  "
        f"[bold cyan]Max Chain:[/bold cyan] {max_chain}  |  "
        f"[bold cyan]Load Factor (N/K):[/bold cyan] {load_factor:.4f}",
        title="[bold green]HashSet Telemetry[/bold green]",
        border_style="green",
    )
    console.print(summary_panel)
    if non_empty_count > 0:
        console.print(table)
    else:
        console.print("[italic dim]All buckets are currently empty.[/italic dim]")


# ============================================================================
# SECTION 3: LEARNER WORKSPACE (Implement Your Solution Here)
# ============================================================================
class MyHashSet:
    """
    Your implementation of LeetCode #705: Design HashSet.
    Implement add(), remove(), and contains() using Separate Chaining.

    Architectural Decisions You Can Make:
    - Option 1 (Bucket array of native Python lists): self.buckets = [[] for _ in range(self.cap)]
    - Option 2 (Bucket array of linked lists / nodes): self.buckets = [None] * self.cap
    """

    def __init__(self):
        # TODO: 1. Choose a prime capacity (e.g. self.cap = 1009)
        # TODO: 2. Initialize self.buckets as a list of empty buckets
        pass

    def add(self, key: int) -> None:
        # TODO: 1. Calculate bucket index: key % self.cap
        # TODO: 2. Check if key already exists in that bucket -> if so, return immediately (no duplicates!)
        # TODO: 3. If key is not present, append it to the bucket
        pass

    def remove(self, key: int) -> None:
        # TODO: 1. Calculate bucket index: key % self.cap
        # TODO: 2. If key exists in that bucket, remove it
        # TODO: 3. If key is not present, do nothing (silent no-op)
        pass

    def contains(self, key: int) -> bool:
        # TODO: 1. Calculate bucket index: key % self.cap
        # TODO: 2. Check if key is present in that bucket -> return True
        # TODO: 3. If absent after scanning bucket, return False
        pass


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #705: DESIGN HASHSET — INTERACTIVE TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing set membership, collision handling, and idempotent insertion[/cyan]",
            border_style="blue",
        )
    )

    passed_count = 0
    total_count = 4

    # -------------------------------------------------------------------------
    # Test Suite 1: Canonical LeetCode Sequence
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 1: Canonical LeetCode Sequence ═══[/bold yellow]"
    )
    try:
        hset = MyHashSet()
        hset.add(1)
        hset.add(2)

        c1 = hset.contains(1)
        c3 = hset.contains(3)
        hset.add(2)  # Duplicate add -> must be idempotent
        c2 = hset.contains(2)
        hset.remove(2)
        c2_after_remove = hset.contains(2)

        failures = []
        if c1 is not True:
            failures.append(f"contains(1) expected True, got {c1}")
        if c3 is not False:
            failures.append(f"contains(3) expected False, got {c3}")
        if c2 is not True:
            failures.append(f"contains(2) after duplicate add expected True, got {c2}")
        if c2_after_remove is not False:
            failures.append(
                f"contains(2) after remove expected False, got {c2_after_remove}"
            )

        if failures:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n" + "\n".join(failures),
                    title="Invariant Breakdown",
                    border_style="red",
                )
            )
            visualize_hashset(hset, title="State After Test 1 Failures")
        else:
            console.print(
                "[bold green]✔ TEST 1 PASSED: Canonical sequence & idempotence validated![/bold green]"
            )
            visualize_hashset(hset, title="State After Test 1 Completion")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Modulo Collision & Deduplication Stress Test
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Modulo Collision & Deduplication Stress Test ═══[/bold yellow]"
    )
    try:
        hset2 = MyHashSet()
        cap, _ = _introspect_hashset(hset2)
        if cap == 0:
            cap = 1009

        base_slot = 77
        key1 = base_slot
        key2 = base_slot + cap
        key3 = base_slot + (2 * cap)

        hset2.add(key1)
        hset2.add(key2)
        hset2.add(key3)
        hset2.add(key2)  # Duplicate insert on colliding key

        r1 = hset2.contains(key1)
        r2 = hset2.contains(key2)
        r3 = hset2.contains(key3)

        # Remove middle colliding key
        hset2.remove(key2)
        r2_del = hset2.contains(key2)
        r1_still = hset2.contains(key1)
        r3_still = hset2.contains(key3)

        # Remove head colliding key
        hset2.remove(key1)
        r1_del = hset2.contains(key1)
        r3_final = hset2.contains(key3)

        c_failures = []
        if r1 is not True:
            c_failures.append(f"key1 expected True, got {r1}")
        if r2 is not True:
            c_failures.append(f"key2 expected True, got {r2}")
        if r3 is not True:
            c_failures.append(f"key3 expected True, got {r3}")
        if r2_del is not False:
            c_failures.append(f"key2 after removal expected False, got {r2_del}")
        if r1_still is not True:
            c_failures.append(f"key1 after key2 removal expected True, got {r1_still}")
        if r3_still is not True:
            c_failures.append(f"key3 after key2 removal expected True, got {r3_still}")
        if r1_del is not False:
            c_failures.append(f"key1 after removal expected False, got {r1_del}")
        if r3_final is not True:
            c_failures.append(f"key3 after key1 removal expected True, got {r3_final}")

        if c_failures:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED (Collision Handling Break)![/bold red]\n"
                    + "\n".join(c_failures),
                    title="Collision Invariant Breakdown",
                    border_style="red",
                )
            )
            visualize_hashset(hset2, title="State on Collision Failure")
        else:
            console.print(
                "[bold green]✔ TEST 2 PASSED: 3-way collision, deduplication & multi-level removal verified![/bold green]"
            )
            visualize_hashset(hset2, title="Collision Chain State")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 2 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 3: Missing Key & Idempotent Remove
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Missing Key & Idempotent Remove ═══[/bold yellow]"
    )
    try:
        hset3 = MyHashSet()
        m_failures = []

        if hset3.contains(999) is not False:
            m_failures.append("contains(999) on fresh set expected False")

        # Removing absent key must be a silent no-op without exception
        try:
            hset3.remove(999)
            hset3.remove(12345)
        except Exception as e:
            m_failures.append(f"remove() on absent key raised exception: {str(e)}")

        hset3.add(500)
        hset3.remove(500)
        hset3.remove(500)  # Double remove must be safe

        if hset3.contains(500) is not False:
            m_failures.append("contains(500) after double remove expected False")

        if m_failures:
            console.print(
                Panel(
                    f"[bold red]TEST 3 FAILED![/bold red]\n" + "\n".join(m_failures),
                    title="Edge Case Breakdown",
                    border_style="red",
                )
            )
        else:
            console.print(
                "[bold green]✔ TEST 3 PASSED: Non-existent keys handled gracefully with False and safe remove![/bold green]"
            )
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 3 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 4: Interleaved 100-Operation Verification Against Python Set
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Interleaved 100-Operation Verification ═══[/bold yellow]"
    )
    try:
        hset4 = MyHashSet()
        ref_set = set()
        random.seed(42)

        interleaved_failures = []
        for op_idx in range(1, 101):
            op_type = random.choice(["add", "remove", "contains"])
            key = random.randint(0, 50)

            if op_type == "add":
                hset4.add(key)
                ref_set.add(key)
            elif op_type == "remove":
                hset4.remove(key)
                ref_set.discard(key)
            elif op_type == "contains":
                got = hset4.contains(key)
                expected = key in ref_set
                if got != expected:
                    interleaved_failures.append(
                        f"Op #{op_idx} contains({key}): expected {expected}, got {got}"
                    )
                    break

        if interleaved_failures:
            console.print(
                Panel(
                    f"[bold red]TEST 4 FAILED (Differential Fuzzing Break)![/bold red]\n"
                    + "\n".join(interleaved_failures),
                    title="Fuzzing Discrepancy",
                    border_style="red",
                )
            )
            visualize_hashset(hset4, title="Fuzzing State Divergence")
        else:
            console.print(
                "[bold green]✔ TEST 4 PASSED: 100 interleaved operations 100% matched Python reference set![/bold green]"
            )
            visualize_hashset(hset4, title="State After 100 Interleaved Operations")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 4 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Final Score
    # -------------------------------------------------------------------------
    score_style = "bold green" if passed_count == total_count else "bold red"
    console.print(
        Panel.fit(
            f"[{score_style}]FINAL BENCHMARK SCORE: {passed_count} / {total_count} SUITES PASSED[/{score_style}]",
            border_style="green" if passed_count == total_count else "red",
        )
    )


if __name__ == "__main__":
    run_all_tests()
