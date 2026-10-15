"""Динамический массив (аналог list) с ручным управлением ёмкостью."""


class DynamicArray:
    def __init__(self, iterable=()):
        self._capacity = 4
        self._size = 0
        self._data = [None] * self._capacity
        for x in iterable:
            self.append(x)

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]

    def __repr__(self):
        return "DynamicArray([" + ", ".join(repr(x) for x in self) + "])"

    def __eq__(self, other):
        if not isinstance(other, DynamicArray) or len(self) != len(other):
            return False
        return all(a == b for a, b in zip(self, other))

    def __contains__(self, value):
        return self.index(value, default=-1) != -1

    def _normalize(self, i):
        if i < 0:
            i += self._size
        if not 0 <= i < self._size:
            raise IndexError("index out of range")
        return i

    def __getitem__(self, i):
        return self._data[self._normalize(i)]

    def __setitem__(self, i, value):
        self._data[self._normalize(i)] = value

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    @property
    def capacity(self):
        return self._capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = value
        self._size += 1

    def insert(self, i, value):
        if i < 0:
            i += self._size
        i = max(0, min(i, self._size))
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        for j in range(self._size, i, -1):
            self._data[j] = self._data[j - 1]
        self._data[i] = value
        self._size += 1

    def pop(self, i=-1):
        i = self._normalize(i)
        value = self._data[i]
        for j in range(i, self._size - 1):
            self._data[j] = self._data[j + 1]
        self._size -= 1
        self._data[self._size] = None
        if self._capacity > 4 and self._size <= self._capacity // 4:
            self._resize(self._capacity // 2)
        return value

    def remove(self, value):
        i = self.index(value, default=-1)
        if i == -1:
            raise ValueError("value not in array")
        self.pop(i)

    def index(self, value, default=None):
        for i in range(self._size):
            if self._data[i] == value:
                return i
        if default is not None:
            return default
        raise ValueError("value not in array")

    def clear(self):
        self.__init__()

    def to_list(self):
        return list(self)
