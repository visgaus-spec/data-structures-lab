"""Хеш-таблица с цепочками из односвязных узлов."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class _Entry:
    key: int
    value: int
    next: _Entry | None = None


class HashTable:
    """Хранит целые ключи и значения. Цепочки растут со стороны головы."""

    def __init__(self):
        self._heads = [None] * 8
        self._size = 0

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return len(self._heads)

    def _index(self, key):
        if type(key) is not int:
            raise TypeError("Ключ должен быть целым числом")
        return key % self.capacity

    def _lookup(self, key):
        index = self._index(key)
        previous = None
        current = self._heads[index]
        while current is not None and current.key != key:
            previous, current = current, current.next
        return index, previous, current

    def find(self, key):
        """Возвращает значение или None, если ключ отсутствует."""
        _, _, entry = self._lookup(key)
        return entry.value if entry else None

    def add(self, key, value):
        """Возвращает True при вставке и False при обновлении."""
        if type(value) is not int:
            raise TypeError("Значение должно быть целым числом")
        index, _, entry = self._lookup(key)
        if entry:
            entry.value = value
            return False

        self._heads[index] = _Entry(key, value, self._heads[index])
        self._size += 1
        if self._size > 3 * self.capacity // 4:
            self._grow()
        return True

    def remove(self, key):
        index, previous, entry = self._lookup(key)
        if entry is None:
            return False
        if previous is None:
            self._heads[index] = entry.next
        else:
            previous.next = entry.next
        self._size -= 1
        return True

    def _grow(self):
        # При удвоении числа корзин меняется остаток от деления ключа.
        old_heads = self._heads
        self._heads = [None] * (2 * self.capacity)
        for entry in old_heads:
            while entry:
                following = entry.next
                index = self._index(entry.key)
                entry.next = self._heads[index]
                self._heads[index] = entry
                entry = following

    def chains(self):
        """Снимок корзин в порядке индексов для вывода в консоль."""
        result = []
        for entry in self._heads:
            chain = []
            while entry:
                chain.append((entry.key, entry.value))
                entry = entry.next
            result.append(chain)
        return result
