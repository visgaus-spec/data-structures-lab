"""АВЛ-дерево (самобалансирующееся двоичное дерево поиска)."""


class _Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def _h(node):
    return node.height if node else 0


def _update(node):
    node.height = 1 + max(_h(node.left), _h(node.right))


def _balance_factor(node):
    return _h(node.left) - _h(node.right)


def _rotate_right(y):
    x = y.left
    y.left = x.right
    x.right = y
    _update(y)
    _update(x)
    return x


def _rotate_left(x):
    y = x.right
    x.right = y.left
    y.left = x
    _update(x)
    _update(y)
    return y


def _rebalance(node):
    _update(node)
    bf = _balance_factor(node)
    if bf > 1:  # левое поддерево тяжелее
        if _balance_factor(node.left) < 0:
            node.left = _rotate_left(node.left)  # LR
        return _rotate_right(node)
    if bf < -1:  # правое поддерево тяжелее
        if _balance_factor(node.right) > 0:
            node.right = _rotate_right(node.right)  # RL
        return _rotate_left(node)
    return node


class AVLTree:
    def __init__(self, iterable=()):
        self._root = None
        self._size = 0
        for x in iterable:
            self.insert(x)

    def __len__(self):
        return self._size

    def __iter__(self):
        yield from self.inorder()

    def __contains__(self, key):
        return self.search(key)

    def __repr__(self):
        return "AVLTree(" + repr(self.inorder()) + ")"

    @property
    def height(self):
        return _h(self._root)

    def insert(self, key):
        """Вставляет ключ. Дубликаты игнорируются. Возвращает True, если вставлен."""
        before = self._size
        self._root = self._insert(self._root, key)
        return self._size > before

    def _insert(self, node, key):
        if node is None:
            self._size += 1
            return _Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node
        return _rebalance(node)

    def delete(self, key):
        """Удаляет ключ. Возвращает True, если ключ был найден."""
        before = self._size
        self._root = self._delete(self._root, key)
        return self._size < before

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            self._size -= 1
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.key = succ.key
            self._size += 1  # следующий вызов вычтет обратно
            node.right = self._delete(node.right, succ.key)
        return _rebalance(node)

    def search(self, key):
        node = self._root
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return True
        return False

    def min(self):
        if self._root is None:
            raise ValueError("tree is empty")
        node = self._root
        while node.left:
            node = node.left
        return node.key

    def max(self):
        if self._root is None:
            raise ValueError("tree is empty")
        node = self._root
        while node.right:
            node = node.right
        return node.key

    def inorder(self):
        result = []

        def walk(node):
            if node:
                walk(node.left)
                result.append(node.key)
                walk(node.right)

        walk(self._root)
        return result

    def is_balanced(self):
        """Проверка инварианта АВЛ (используется в тестах)."""

        def check(node):
            if node is None:
                return True, 0
            ok_l, hl = check(node.left)
            ok_r, hr = check(node.right)
            ok = ok_l and ok_r and abs(hl - hr) <= 1 and node.height == 1 + max(hl, hr)
            return ok, 1 + max(hl, hr)

        return check(self._root)[0]
