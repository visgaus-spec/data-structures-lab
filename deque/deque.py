"""Дек (двусторонняя очередь) на двусвязном списке."""


class _Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class Deque:
    def __init__(self, iterable=()):
        self._head = None
        self._tail = None
        self._size = 0
        for x in iterable:
            self.append(x)

    def __len__(self):
        return self._size

    def __iter__(self):
        node = self._head
        while node:
            yield node.value
            node = node.next

    def __repr__(self):
        return "Deque([" + ", ".join(repr(x) for x in self) + "])"

    def is_empty(self):
        return self._size == 0

    def append(self, value):
        node = _Node(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            node.prev = self._tail
            self._tail.next = node
            self._tail = node
        self._size += 1

    def appendleft(self, value):
        node = _Node(value)
        if self._head is None:
            self._head = self._tail = node
        else:
            node.next = self._head
            self._head.prev = node
            self._head = node
        self._size += 1

    def pop(self):
        if self._tail is None:
            raise IndexError("pop from empty deque")
        node = self._tail
        self._tail = node.prev
        if self._tail is None:
            self._head = None
        else:
            self._tail.next = None
        self._size -= 1
        return node.value

    def popleft(self):
        if self._head is None:
            raise IndexError("pop from empty deque")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        else:
            self._head.prev = None
        self._size -= 1
        return node.value

    def peek(self):
        """Последний элемент без удаления."""
        if self._tail is None:
            raise IndexError("peek from empty deque")
        return self._tail.value

    def peekleft(self):
        """Первый элемент без удаления."""
        if self._head is None:
            raise IndexError("peek from empty deque")
        return self._head.value

    def clear(self):
        self._head = self._tail = None
        self._size = 0
