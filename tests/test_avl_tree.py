import math
import random
import pytest
from structures import AVLTree


def test_insert_search():
    t = AVLTree()
    for x in [5, 3, 8, 1, 4]:
        assert t.insert(x)
    assert not t.insert(5)  # дубликат
    assert len(t) == 5
    assert 4 in t and 99 not in t
    assert t.inorder() == [1, 3, 4, 5, 8]


@pytest.mark.parametrize("keys", [[1, 2, 3], [3, 2, 1], [1, 3, 2], [3, 1, 2]])
def test_rotations_all_cases(keys):
    t = AVLTree(keys)
    assert t.is_balanced()
    assert t.height == 2
    assert t.inorder() == [1, 2, 3]


def test_sorted_insert_stays_balanced():
    n = 1000
    t = AVLTree(range(n))
    assert t.is_balanced()
    assert t.height <= 1.45 * math.log2(n + 2)


def test_delete_cases():
    t = AVLTree([5, 3, 8, 1, 4, 7, 9])
    assert t.delete(1)      # лист
    assert t.delete(8)      # два потомка
    assert t.delete(5)      # корень
    assert not t.delete(100)
    assert t.inorder() == [3, 4, 7, 9]
    assert len(t) == 4
    assert t.is_balanced()


def test_min_max_empty():
    t = AVLTree([4, 2, 9])
    assert t.min() == 2 and t.max() == 9
    with pytest.raises(ValueError):
        AVLTree().min()
    with pytest.raises(ValueError):
        AVLTree().max()


def test_random_operations_against_set():
    rng = random.Random(42)
    t, ref = AVLTree(), set()
    for _ in range(2000):
        x = rng.randint(0, 300)
        if rng.random() < 0.6:
            t.insert(x)
            ref.add(x)
        else:
            t.delete(x)
            ref.discard(x)
        assert len(t) == len(ref)
    assert t.inorder() == sorted(ref)
    assert t.is_balanced()
