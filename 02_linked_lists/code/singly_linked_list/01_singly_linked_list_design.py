from __future__ import annotations

"""
Problem: Design Singly Linked List (LeetCode #707)
Difficulty: Medium
Subpackage: 02_linked_lists/code/singly_linked_list/

Problem Statement:
Design your implementation of the linked list. You can choose to use a singly or doubly linked list.
A node in a singly linked list should have two attributes: val and next. val is the value of the current node,
and next is a pointer/reference to the next node.

Implement the MyLinkedList class:
• MyLinkedList() Initializes the MyLinkedList object.
• int get(int index) Get the value of the index-th node in the linked list. If the index is invalid, return -1.
• void addAtHead(int val) Add a node of value val before the first element of the linked list. After the insertion,
  the new node will be the first node of the linked list.
• void addAtTail(int val) Append a node of value val as the last element of the linked list.
• void addAtIndex(int index, int val) Add a node of value val before the index-th node in the linked list.
  If index equals the length of the linked list, the node will be appended to the end of the linked list.
  If index is greater than the length, the node will not be inserted.
• void deleteAtIndex(int index) Delete the index-th node in the linked list, if the index is valid.

Constraints:
• 0 <= index, val <= 1000
• Please do not use the built-in LinkedList library or Python list as storage.
• At most 2000 calls will be made to get, addAtHead, addAtTail, addAtIndex and deleteAtIndex.

Complexity Targets:
• addAtHead: O(1) time complexity.
• get, addAtTail, addAtIndex, deleteAtIndex: O(N) time complexity (or O(1) tail with tail pointer).
• Space Complexity: O(N) where N is the number of nodes stored.

Benchmark Test Cases:
Operations:
1. MyLinkedList()
2. addAtHead(1)         -> List: 1 -> None
3. addAtTail(3)         -> List: 1 -> 3 -> None
4. addAtIndex(1, 2)     -> List: 1 -> 2 -> 3 -> None (2 inserted at index 1)
5. get(1)               -> Returns 2
6. deleteAtIndex(1)     -> List: 1 -> 3 -> None (index 1 deleted)
7. get(1)               -> Returns 3
8. get(3)               -> Returns -1 (index 3 out of bounds)

"""

from dataclasses import dataclass
from typing import Any, TypedDict, override

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

cs = Console()


@dataclass
class Node:
    val: Any | None = None
    next: Node | None = None


class MyLinkedList:
    """
    Singly Linked List Implementation using Pure Pointer Traversal & Sentinel Dummy Head.

    WHAT CHANGED & WHY:
    1. Replaced internal dictionary metadata / list storage with `self.size: int` and `self.dummy: Node`.
       - WHY: LeetCode and technical interviews strictly prohibit backing dynamic arrays (list_nodes).
       - A real linked list relies purely on heap memory node pointers (`curr = curr.next`).
    2. Implemented `__getitem__(index)` with pure pointer hopping:
       - Index -1 -> Returns `self.dummy` (the anchor / predecessor of head at index 0).
       - Index 0 to size-1 -> Walks `index + 1` steps from `self.dummy` to reach the exact target node.
    3. Unified `addAtHead` and `addAtTail` to delegate to `addAtIndex`:
       - `addAtHead(val)` -> `addAtIndex(0, val)`
       - `addAtTail(val)` -> `addAtIndex(self.size, val)`
    4. Exact LeetCode #707 Contract Conformance:
       - `get(index)`: Returns `-1` for invalid / out-of-bound indices (never raises IndexError).
       - `addAtIndex(index, val)`: Silent no-op if `index > self.size`; clamps negative indices to 0.
       - `deleteAtIndex(index)`: Silent no-op if `index < 0` or `index >= self.size`.
    """

    def __init__(self) -> None:
        # WHAT: Sentinel dummy node permanently sitting at virtual index -1
        # WHY: Eliminates all head-boundary special casing (deleting head, inserting at empty list)
        self.dummy: Node = Node(0, None)
        # WHAT: Track number of real data nodes (excluding the dummy)
        # WHY: Allows O(1) bounds checking before performing O(N) pointer traversals
        self.size: int = 0

    def __getitem__(self, index: int) -> Node | None:
        """
        Pure pointer traversal helper.
        Index -1: Returns self.dummy (predecessor to index 0).
        Index 0..size-1: Returns the node sitting at that 0-based position.
        """
        if index < -1 or index >= self.size:
            return None

        # Start cursor at dummy (index -1)
        curr: Node | None = self.dummy
        # Take (index + 1) steps forward:
        # - index = -1 -> range(0) -> 0 steps -> returns self.dummy
        # - index = 0  -> range(1) -> 1 step  -> returns self.dummy.next (head)
        # - index = k  -> range(k+1) -> k+1 steps -> returns node at index k
        for _ in range(index + 1):
            if curr is not None:
                curr = curr.next

        return curr

    def get(self, index: int) -> int:
        """
        Get value of index-th node (0-indexed). Returns -1 if index is invalid.
        Time: O(index) = O(N) pure pointer traversal.
        """
        if index < 0 or index >= self.size:
            return -1

        target_node = self.__getitem__(index)
        return target_node.val if target_node is not None else -1

    def addAtIndex(self, index: int, val: Any) -> None:
        """
        Add node before index-th node.
        - If index > size: Do nothing (silent return).
        - If index < 0: Insert at head (index = 0).
        - If index == size: Appended to end of list.
        Time: O(index) = O(N).
        """
        if index > self.size:
            return

        index = max(0, index)

        # Grab the predecessor node at position (index - 1)
        # When index == 0, __getitem__(-1) returns self.dummy!
        prev_node = self.__getitem__(index - 1)
        if prev_node is None:
            return

        # Splice new node into the pointer chain
        # 1. Point new_node.next to the downstream node (prev_node.next)
        # 2. Re-point prev_node.next to new_node
        new_node = Node(val, prev_node.next)
        prev_node.next = new_node

        self.size += 1

    def addAtHead(self, val: Any) -> None:
        """Add node of value val before the first element. Time: O(1)."""
        self.addAtIndex(0, val)

    def addAtTail(self, val: Any) -> None:
        """Append node of value val as the last element. Time: O(N)."""
        self.addAtIndex(self.size, val)

    def deleteAtIndex(self, index: int) -> None:
        """
        Delete index-th node if index is valid (0 <= index < size).
        Time: O(index) = O(N).
        """
        if index < 0 or index >= self.size:
            return

        # Grab the predecessor node at (index - 1)
        prev_node = self.__getitem__(index - 1)
        if prev_node is None or prev_node.next is None:
            return

        # Bypass the target node: bridge prev_node directly to target.next
        prev_node.next = prev_node.next.next

        self.size -= 1


def _node_label(node: Node | None, dummy: Node | None) -> str:
    if node is None:
        return "None"
    if dummy is not None and node is dummy:
        return "(dummy)"
    return f"[{node.val}]"


def show(ll: MyLinkedList, label: str) -> None:
    """Pretty-print the pure pointer dummy chain. Debug only."""
    dummy = getattr(ll, "dummy", None)
    length = getattr(ll, "size", None)
    if length is None and hasattr(ll, "_meta_data") and isinstance(ll._meta_data, dict):
        length = ll._meta_data.get("length", 0)

    chain: list[str] = []
    seen: set[int] = set()
    cur = dummy
    while cur is not None:
        if id(cur) in seen:
            chain.append("CYCLE")
            break
        seen.add(id(cur))
        chain.append(_node_label(cur, dummy))
        cur = cur.next
    else:
        chain.append("None")

    body = f"chain   {' ──► '.join(chain)}\nlength  {length}"
    cs.print(Panel(Text(body), title=label, border_style="cyan", expand=False))


def check(label: str, got: Any, expected: Any) -> None:
    ok = got == expected
    mark = "[bold green]PASS[/bold green]" if ok else "[bold red]FAIL[/bold red]"
    cs.print(f"  {label}  got={got!r}  expected={expected!r}  {mark}")


if __name__ == "__main__":
    # Test suite matching LeetCode #707 standard sequence
    ll = MyLinkedList()
    show(ll, "Initialized empty MyLinkedList")

    # 1. addAtHead(1) -> List: 1 -> None
    ll.addAtHead(1)
    show(ll, "After addAtHead(1)")

    # 2. addAtTail(3) -> List: 1 -> 3 -> None
    ll.addAtTail(3)
    show(ll, "After addAtTail(3)")

    # 3. addAtIndex(1, 2) -> List: 1 -> 2 -> 3 -> None
    ll.addAtIndex(1, 2)
    show(ll, "After addAtIndex(1, 2)")

    # 4. get(1) -> Returns 2
    val1 = ll.get(1)
    check("get(1)", val1, 2)
    show(ll, "After get(1)")

    # 5. deleteAtIndex(1) -> List: 1 -> 3 -> None
    ll.deleteAtIndex(1)
    show(ll, "After deleteAtIndex(1)")

    # 6. get(1) -> Returns 3
    val2 = ll.get(1)
    check("get(1)", val2, 3)
    show(ll, "After get(1)")

    # 7. get(3) -> Returns -1 (index out of bounds)
    val3 = ll.get(3)
    check("get(3)", val3, -1)
    show(ll, "After get(3)")

    cs.rule("Additional Edge Case Tests")

    # Test empty list get
    ll2 = MyLinkedList()
    check("get(0) on empty", ll2.get(0), -1)
    show(ll2, "empty list after get(0)")

    # Test addAtIndex at head (index 0)
    ll3 = MyLinkedList()
    ll3.addAtIndex(0, 10)
    check("addAtIndex(0, 10) on empty", ll3.get(0), 10)
    show(ll3, "After addAtIndex(0, 10)")

    # Test addAtIndex at tail (index == length)
    ll3.addAtIndex(1, 20)
    check("addAtIndex(1, 20) at tail", ll3.get(1), 20)
    show(ll3, "After addAtIndex(1, 20)")

    # Test addAtIndex beyond length (should not insert)
    ll3.addAtIndex(5, 30)
    check("addAtIndex(5, 30) beyond length", ll3.get(2), -1)
    show(ll3, "After addAtIndex(5, 30)")

    # Test delete at head
    ll4 = MyLinkedList()
    ll4.addAtHead(1)
    ll4.addAtHead(2)
    ll4.addAtHead(3)
    show(ll4, "Before deleteAtIndex(0)")
    ll4.deleteAtIndex(0)
    check("deleteAtIndex(0) head", ll4.get(0), 2)
    show(ll4, "After deleteAtIndex(0)")

    # Test delete at tail
    ll4.deleteAtIndex(1)
    check("deleteAtIndex(1) tail", ll4.get(1), -1)
    show(ll4, "After deleteAtIndex(1)")

    cs.rule("All Tests Complete")
