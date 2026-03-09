#!/usr/bin/env python3
"""
Simple singly linked list implementation.

Features:
- Node class with `data` and `next` pointers.
- LinkedList class supporting:
    * append(value)          – add to the end
    * prepend(value)         – add to the front
    * insert(index, value)   – insert at a specific position
    * delete(value)          – remove first occurrence
    * find(value) -> Node    – locate a node
    * __len__()              – length of the list
    * __iter__()             – iterate over values
    * __repr__()             – readable representation
"""


class Node:
    """A node in a singly linked list."""
    __slots__ = ("data", "next")

    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

    def __repr__(self):
        return f"Node({self.data!r})"


class LinkedList:
    """Singly linked list container."""

    def __init__(self):
        self.head = None
        self._size = 0

    # ------------------------------------------------------------------ #
    # Basic mutators
    # ------------------------------------------------------------------ #
    def append(self, value):
        """Add `value` to the end of the list."""
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node
        self._size += 1

    def prepend(self, value):
        """Add `value` to the front of the list."""
        self.head = Node(value, self.head)
        self._size += 1

    def insert(self, index, value):
        """Insert `value` before the element at `index`."""
        if index < 0 or index > self._size:
            raise IndexError("list index out of range")
        if index == 0:
            self.prepend(value)
            return
        cur = self.head
        for _ in range(index - 1):
            cur = cur.next
        cur.next = Node(value, cur.next)
        self._size += 1

    # ------------------------------------------------------------------ #
    # Deletion / search
    # ------------------------------------------------------------------ #
    def delete(self, value):
        """Remove the first node containing `value`."""
        cur = self.head
        prev = None
        while cur:
            if cur.data == value:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False  # not found

    def find(self, value):
        """Return the first node containing `value`, or None."""
        cur = self.head
        while cur:
            if cur.data == value:
                return cur
            cur = cur.next
        return None

    # ------------------------------------------------------------------ #
    # Utility methods
    # ------------------------------------------------------------------ #
    def __len__(self):
        return self._size

    def __iter__(self):
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next

    def __repr__(self):
        values = ", ".join(repr(v) for v in self)
        return f"LinkedList([{values}])"


# ---------------------------------------------------------------------- #
# Simple self‑test (executed when run as a script)
# ---------------------------------------------------------------------- #
if __name__ == "__main__":
    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.prepend(5)
    ll.insert(2, 15)   # list now: 5, 10, 15, 20
    print("Current list:", ll)

    ll.delete(10)
    print("After deleting 10:", ll)

    node = ll.find(15)
    print("Found node:", node)

    print("Iterating:", list(ll))
    print("Length:", len(ll))
