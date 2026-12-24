"""LRU-кеш с индексом по ключу и кольцевым двусвязным списком."""


class _Link:
    __slots__ = ("key", "newer", "older", "value")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.older = self.newer = self

    def detach(self):
        self.older.newer = self.newer
        self.newer.older = self.older


class LRUCache:
    """У границы кольца справа находится самая старая запись, слева — свежая."""

    def __init__(self, capacity):
        if type(capacity) is not int:
            raise TypeError("Ожидается целая ёмкость")
        if capacity < 1:
            raise ValueError("Кеш должен вмещать хотя бы одну запись")
        self._limit = capacity
        self._boundary = _Link()
        self._index = {}

    @property
    def capacity(self):
        return self._limit

    def __len__(self):
        return len(self._index)

    def _touch(self, link):
        link.detach()
        newest = self._boundary.older
        link.older, link.newer = newest, self._boundary
        newest.newer = self._boundary.older = link

    def find_by_key(self, key):
        if type(key) is not int:
            raise TypeError("Ключ должен быть целым числом")
        link = self._index.get(key)
        if link is None:
            return None
        self._touch(link)
        return link.value

    def add(self, key, value):
        """И вставка, и замена значения делают запись самой свежей."""
        if type(key) is not int or type(value) is not int:
            raise TypeError("Ключ и значение должны быть целыми числами")
        is_new = key not in self._index
        if is_new:
            self._index[key] = _Link(key, value)
        else:
            self._index[key].value = value
        self._touch(self._index[key])

        if len(self) > self.capacity:
            oldest = self._boundary.newer
            oldest.detach()
            del self._index[oldest.key]
        return is_new

    def items(self):
        """Пары от самой свежей к самой старой без изменения порядка."""
        result = []
        link = self._boundary.older
        while link is not self._boundary:
            result.append((link.key, link.value))
            link = link.older
        return result
