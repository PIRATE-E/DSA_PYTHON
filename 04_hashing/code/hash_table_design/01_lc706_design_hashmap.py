"""
==============================================================================
PROBLEM HEADER & DOCSTRING (LeetCode #706: Design HashMap)
==============================================================================
Problem Statement:
    Design a HashMap without using any built-in hash table libraries.

    Implement the MyHashMap class:
    * MyHashMap(): Initializes the object with an empty map.
    * void put(int key, int value): Inserts a (key, value) pair into the HashMap.
      If the key already exists in the map, update the corresponding value.
    * int get(int key): Returns the value to which the specified key is mapped,
      or -1 if this map contains no mapping for the key.
    * void remove(int key): Removes the key and its corresponding value if the
      map contains the mapping for the key.

Constraints:
    * 0 <= key, value <= 10^6
    * At most 10^4 calls will be made to put, get, and remove.

Complexity Targets:
    * Time Complexity:  O(1) average time for put, get, and remove.
                        O(N) worst-case time if all keys hash to the same bucket.
    * Space Complexity: O(K + N) where K is table capacity (e.g. 1009) and N is the
                        number of unique keys stored.

Architectural Pseudocode & Guided Hints:
    Phase 1: Prime Capacity & Bucket Initialization
        - Choose a prime capacity (e.g., self.cap = 1009) to avoid periodic collision clustering.
        - Pre-allocate a list of bucket arrays: self.buckets = [[] for _ in range(self.cap)]
        - Each bucket will hold a list of pairs: [[key1, val1], [key2, val2], ...]

    Phase 2: Modulo Arithmetic Hash Function
        - Hash index formula: idx = key % self.cap

    Phase 3: Separate Chaining Invariants
        - put(key, value):
            1. idx = key % self.cap
            2. Scan self.buckets[idx]: if pair[0] == key, update pair[1] = value and return.
            3. If loop finishes without finding key, append [key, value] to the bucket.
        - get(key):
            1. idx = key % self.cap
            2. Scan self.buckets[idx]: if pair[0] == key, return pair[1].
            3. If not found, return -1.
        - remove(key):
            1. idx = key % self.cap
            2. Scan with enumerate: if pair[0] == key, del self.buckets[idx][i] and return.
==============================================================================
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()


# ============================================================================
# SECTION 1: DATA CLASS SKELETONS / BARE STRUCTURES
# ============================================================================
# (No custom class strictly required; buckets can hold raw [key, val] pairs)


# ============================================================================
# SECTION 2: TEST HARNESS HELPERS & RICH STATE VISUALIZERS (DO NOT MODIFY)
# ============================================================================
def _introspect_hashmap(map_obj):
    """Safely extracts hashmap internals regardless of naming conventions."""
    cap = getattr(map_obj, "cap", getattr(map_obj, "capacity", 0))
    buckets = getattr(
        map_obj, "buckets", getattr(map_obj, "table", getattr(map_obj, "data", []))
    )
    if cap == 0 and buckets:
        cap = len(buckets)
    return cap, buckets


def visualize_hashmap(map_obj, title: str = "HashMap State"):
    """Renders a visual Rich table showing non-empty buckets, collision chains, and load factor."""
    cap, buckets = _introspect_hashmap(map_obj)
    if not buckets:
        console.print("[dim italic]HashMap is empty or uninitialized.[/dim italic]")
        return

    total_keys = 0
    max_chain = 0
    non_empty_count = 0

    table = Table(title=title, title_style="bold magenta", border_style="cyan")
    table.add_column("Bucket #", justify="center", style="bold yellow", width=12)
    table.add_column("Chain Length", justify="center", style="bold cyan", width=14)
    table.add_column("Chained Items [Key : Value]", justify="left", style="green")

    for idx, bucket in enumerate(buckets):
        if bucket:
            non_empty_count += 1
            chain_len = len(bucket)
            total_keys += chain_len
            max_chain = max(max_chain, chain_len)

            chain_str = " ──► ".join(
                f"[bold white]\\[{k} : {v}][/bold white]" for k, v in bucket
            )
            table.add_row(f"Slot {idx}", str(chain_len), chain_str)

    load_factor = total_keys / cap if cap > 0 else 0.0

    summary_panel = Panel(
        f"[bold cyan]Capacity (K):[/bold cyan] {cap} (Prime)  |  "
        f"[bold cyan]Total Keys (N):[/bold cyan] {total_keys}  |  "
        f"[bold cyan]Active Buckets:[/bold cyan] {non_empty_count}  |  "
        f"[bold cyan]Max Chain:[/bold cyan] {max_chain}  |  "
        f"[bold cyan]Load Factor (N/K):[/bold cyan] {load_factor:.4f}",
        title="[bold green]HashMap Telemetry[/bold green]",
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


class BucketNode:
    def __init__(self, key: int, value: int) -> None:
        self.key: int = key
        self.value: int = value
        self.next: BucketNode | None = None

    def __repr__(self) -> str:
        return f"BucketNode({self.key}: {self.value})"


class BucketLinkedList:
    """
    Singly linked list with dummy_head and dummy_tail sentinels for separate chaining.
    Data nodes reside strictly between dummy_head and dummy_tail:
      dummy_head (-1) ──► [Node_1] ──► [Node_2] ──► ... ──► dummy_tail (-10)
    """

    def __init__(self, head: BucketNode | None = None, hash: int = 0) -> None:
        # Sentinel head: guarantees every data node always has a non-None predecessor
        self.dummy_head: BucketNode = BucketNode(-1, -1)
        # Sentinel tail: marks the boundary end of the bucket chain
        self.dummy_tail: BucketNode = BucketNode(-10, -10)
        if head is not None:
            self.dummy_head.next = head
            head.next = self.dummy_tail
            self.size: int = 1
        else:
            self.dummy_head.next = self.dummy_tail
            self.size: int = 0

    def insert_node(self, new_node: BucketNode) -> None:
        """
        WHAT CHANGED & WHY:
        1. Fixed overwrite fallthrough: Previously, matching `curr.key == new_node.key`
           did a `break`, which exited the loop and still executed the append logic below,
           creating a duplicate node. We now `return` immediately upon overwriting.
        2. Fixed tail append location: Traversal stops when `curr.next is self.dummy_tail`.
           At that point, `curr` is the last real data node (or dummy_head if empty).
           We splice `new_node` between `curr` and `self.dummy_tail`, keeping all nodes inside
           the searchable boundary.
        """
        curr = self.dummy_head
        # Walk until curr is the node right before dummy_tail
        while curr.next and curr.next is not self.dummy_tail:
            if curr.next.key == new_node.key:
                # Key exists: update value and exit immediately to prevent duplicate insertion
                curr.next.value = new_node.value
                return
            curr = curr.next

        # Key does not exist: curr.next is self.dummy_tail.
        # Splice new_node cleanly between curr and self.dummy_tail:
        new_node.next = self.dummy_tail
        curr.next = new_node
        self.size += 1

    def delete_node(self, active_node: BucketNode) -> BucketNode | None:
        """
        WHAT CHANGED & WHY:
        1. Fixed deletion target mismatch: In a singly linked list, deletion requires
           mutating the PREDECESSOR's pointer (`curr.next = target.next`).
           Previously, checking `if curr.key == active_node.key:` and doing
           `curr.next = curr.next.next` actually deleted `curr.next` instead of `curr`!
        2. Predecessor traversal: By starting `curr` at `self.dummy_head` and checking
           `curr.next.key == active_node.key`, `curr` is always the predecessor of the
           target node.
        3. Severed reference: Target node's `.next` is set to None upon unlinking.
        """
        curr = self.dummy_head
        while curr.next and curr.next is not self.dummy_tail:
            if curr.next.key == active_node.key:
                target = curr.next
                # Bypass target node
                curr.next = target.next
                target.next = None  # Clean severance
                self.size -= 1
                return target
            curr = curr.next
        return None

    def search_node(self, active_node: BucketNode) -> BucketNode | None:
        """
        WHAT CHANGED & WHY:
        Fixed loop condition: Previously `while curr and curr.next is not self.dummy_tail:`
        stopped one node too early (missing the final data node before dummy_tail).
        Now checks each real data node `curr` until `curr is self.dummy_tail`.
        """
        curr = self.dummy_head.next
        while curr and curr is not self.dummy_tail:
            if curr.key == active_node.key:
                return curr
            curr = curr.next
        return None

    def __iter__(self):
        """Yields (key, value) pairs so Rich visualizer can inspect bucket contents."""
        curr = self.dummy_head.next
        while curr and curr is not self.dummy_tail:
            yield (curr.key, curr.value)
            curr = curr.next

    def __len__(self) -> int:
        return self.size


class MyHashMap:
    """
    Your implementation of LeetCode #706: Design HashMap.
    Implement put(), get(), and remove() using Separate Chaining.
    """

    def __init__(self):
        # Target prime capacity to distribute hash modulo evenly
        self.cap: int = 1009
        self.size: int = self.cap  # Alias for backward-compatibility with user's naming
        self.buckets: list[BucketLinkedList | None] = [None] * self.cap
        self.hashtable: list[BucketLinkedList | None] = self.buckets  # Alias

    def put(self, key: int, value: int) -> None:
        hash_v = hash(key)
        bucket_inx = hash_v % self.cap

        if not (bucket_ll := self.buckets[bucket_inx]):
            # No collision: initialize new bucket with first node
            bucket_ll = BucketLinkedList(BucketNode(key, value), hash_v)
            self.buckets[bucket_inx] = bucket_ll
        else:
            # Collision or existing bucket: insert or overwrite
            bucket_ll.insert_node(BucketNode(key, value))

    def get(self, key: int) -> int:
        hash_v = hash(key)
        bucket_inx = hash_v % self.cap

        if not (bucket_ll := self.buckets[bucket_inx]):
            return -1

        active_node = bucket_ll.search_node(BucketNode(key, -100))
        if not active_node:
            return -1
        return active_node.value

    def remove(self, key: int) -> None:
        hash_v = hash(key)
        bucket_inx = hash_v % self.cap

        bucket_ll = self.buckets[bucket_inx]
        if not bucket_ll:
            return

        active_node = bucket_ll.delete_node(BucketNode(key, -100))
        if not active_node:
            return
        return


# ============================================================================
# SECTION 4: INTERACTIVE RICH BENCHMARK SUITE (DO NOT MODIFY)
# ============================================================================
def run_all_tests():
    console.print(
        Panel.fit(
            "[bold white on blue] LEETCODE #706: DESIGN HASHMAP — INTERACTIVE TEST HARNESS [/bold white on blue]\n"
            "[cyan]Stress-testing separate chaining, collision handling, and key overwrites[/cyan]",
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
        hmap = MyHashMap()
        hmap.put(1, 1)
        hmap.put(2, 2)

        v1 = hmap.get(1)
        v3 = hmap.get(3)
        hmap.put(2, 1)  # Overwrite key 2 -> value 1
        v2_updated = hmap.get(2)
        hmap.remove(2)  # Remove key 2
        v2_after_remove = hmap.get(2)

        failures = []
        if v1 != 1:
            failures.append(f"get(1) expected 1, got {v1}")
        if v3 != -1:
            failures.append(f"get(3) expected -1, got {v3}")
        if v2_updated != 1:
            failures.append(f"get(2) after overwrite expected 1, got {v2_updated}")
        if v2_after_remove != -1:
            failures.append(f"get(2) after remove expected -1, got {v2_after_remove}")

        if failures:
            console.print(
                Panel(
                    f"[bold red]TEST 1 FAILED![/bold red]\n" + "\n".join(failures),
                    title="Invariant Breakdown",
                    border_style="red",
                )
            )
            visualize_hashmap(hmap, title="State After Test 1 Failures")
        else:
            console.print(
                "[bold green]✔ TEST 1 PASSED: Canonical sequence & overwrite validated![/bold green]"
            )
            visualize_hashmap(hmap, title="State After Test 1 Completion")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 1 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 2: Modulo Collision Stress Test
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 2: Modulo Collision Stress Test ═══[/bold yellow]"
    )
    try:
        hmap2 = MyHashMap()
        cap, _ = _introspect_hashmap(hmap2)
        if cap == 0:
            cap = 1009

        # Force 3 keys to hash to the exact same bucket!
        base_slot = 42
        key1 = base_slot
        key2 = base_slot + cap
        key3 = base_slot + (2 * cap)

        hmap2.put(key1, 100)
        hmap2.put(key2, 200)
        hmap2.put(key3, 300)

        r1 = hmap2.get(key1)
        r2 = hmap2.get(key2)
        r3 = hmap2.get(key3)

        # Overwrite middle colliding key
        hmap2.put(key2, 999)
        r2_up = hmap2.get(key2)

        # Remove head of collision chain
        hmap2.remove(key1)
        r1_del = hmap2.get(key1)
        r3_still_there = hmap2.get(key3)

        c_failures = []
        if r1 != 100:
            c_failures.append(f"key1 expected 100, got {r1}")
        if r2 != 200:
            c_failures.append(f"key2 expected 200, got {r2}")
        if r3 != 300:
            c_failures.append(f"key3 expected 300, got {r3}")
        if r2_up != 999:
            c_failures.append(f"key2 overwrite expected 999, got {r2_up}")
        if r1_del != -1:
            c_failures.append(f"key1 after remove expected -1, got {r1_del}")
        if r3_still_there != 300:
            c_failures.append(
                f"key3 after key1 removal expected 300, got {r3_still_there}"
            )

        if c_failures:
            console.print(
                Panel(
                    f"[bold red]TEST 2 FAILED (Collision Handling Break)![/bold red]\n"
                    + "\n".join(c_failures),
                    title="Collision Invariant Breakdown",
                    border_style="red",
                )
            )
            visualize_hashmap(hmap2, title="State on Collision Failure")
        else:
            console.print(
                "[bold green]✔ TEST 2 PASSED: 3-way collision, middle overwrite & chain deletion verified![/bold green]"
            )
            visualize_hashmap(hmap2, title="Collision Chain State")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 2 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 3: Missing Key & Idempotent Silent Remove
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 3: Missing Key & Idempotent Remove ═══[/bold yellow]"
    )
    try:
        hmap3 = MyHashMap()
        m1 = hmap3.get(99999)
        hmap3.remove(99999)  # Should not raise exception
        m2 = hmap3.get(99999)

        if m1 == -1 and m2 == -1:
            console.print(
                "[bold green]✔ TEST 3 PASSED: Non-existent keys handled gracefully with -1 and safe remove![/bold green]"
            )
            passed_count += 1
        else:
            console.print(
                f"[bold red]TEST 3 FAILED: Expected -1, got m1={m1}, m2={m2}[/bold red]"
            )
    except Exception as e:
        console.print(f"[bold red]TEST 3 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Test Suite 4: Interleaved Burst & Comprehensive Overwrite
    # -------------------------------------------------------------------------
    console.print(
        "\n[bold yellow]═══ TEST SUITE 4: Interleaved 100-Operation Verification ═══[/bold yellow]"
    )
    try:
        hmap4 = MyHashMap()
        reference = {}
        burst_failed = False

        for i in range(100):
            k = (i * 37) % 500  # Spread across 500 keys
            v = i * 10
            hmap4.put(k, v)
            reference[k] = v

        # Verify all
        for k, v in reference.items():
            got = hmap4.get(k)
            if got != v:
                console.print(
                    f"[bold red]Mismatch for key {k}: expected {v}, got {got}[/bold red]"
                )
                burst_failed = True
                break

        if not burst_failed:
            console.print(
                "[bold green]✔ TEST 4 PASSED: 100 interleaved operations 100% matched Python reference dict![/bold green]"
            )
            visualize_hashmap(hmap4, title="HashMap State After 100 Burst Operations")
            passed_count += 1
    except Exception as e:
        console.print(f"[bold red]TEST 4 CRASHED: {escape(str(e))}[/bold red]")

    # -------------------------------------------------------------------------
    # Final Scorecard
    # -------------------------------------------------------------------------
    score_style = "bold green" if passed_count == total_count else "bold red"
    console.print(
        Panel.fit(
            f"[{score_style}]FINAL BENCHMARK SCORE: {passed_count} / {total_count} SUITES PASSED[/{score_style}]",
            border_style="magenta",
        )
    )


if __name__ == "__main__":
    run_all_tests()
