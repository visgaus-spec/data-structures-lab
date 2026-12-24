"""Односвязный список."""


class _Node:
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, iterable=()):
        self._head = None
        self._size = 0
        for x in iterable:
            self.push_back(x)

    def __len__(self):
        return self._size

    def __iter__(self):
        node = self._head
        while node:
            yield node.value
            node = node.next

    def __repr__(self):
        return "LinkedList([" + ", ".join(repr(x) for x in self) + "])"

    def __contains__(self, value):
        return self.find(value) != -1

    def __getitem__(self, i):
        return self._node_at(i).value

    def __setitem__(self, i, value):
        self._node_at(i).value = value

    def _node_at(self, i):
        if i < 0:
            i += self._size
        if not 0 <= i < self._size:
            raise IndexError("index out of range")
        node = self._head
        for _ in range(i):
            node = node.next
        return node

    def push_front(self, value):
        self._head = _Node(value, self._head)
        self._size += 1

    def push_back(self, value):
        node = _Node(value)
        if self._head is None:
            self._head = node
        else:
            cur = self._head
            while cur.next:
                cur = cur.next
            cur.next = node
        self._size += 1

    def insert(self, i, value):
        if i < 0:
            i += self._size
        i = max(0, min(i, self._size))
        if i == 0:
            return self.push_front(value)
        prev = self._node_at(i - 1)
        prev.next = _Node(value, prev.next)
        self._size += 1

    def pop_front(self):
        if self._head is None:
            raise IndexError("pop from empty list")
        node = self._head
        self._head = node.next
        self._size -= 1
        return node.value

    def pop_back(self):
        if self._head is None:
            raise IndexError("pop from empty list")
        if self._head.next is None:
            return self.pop_front()
        prev = self._head
        while prev.next.next:
            prev = prev.next
        value = prev.next.value
        prev.next = None
        self._size -= 1
        return value

    def remove(self, value):
        prev, cur = None, self._head
        while cur:
            if cur.value == value:
                if prev:
                    prev.next = cur.next
                else:
                    self._head = cur.next
                self._size -= 1
                return
            prev, cur = cur, cur.next
        raise ValueError("value not in list")

    def find(self, value):
        for i, x in enumerate(self):
            if x == value:
                return i
        return -1

    def reverse(self):
        prev, cur = None, self._head
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        self._head = prev

    def to_list(self):
        return list(self)
