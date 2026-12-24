import pytest
from .dynamic_array import DynamicArray


def test_append_and_len():
    a = DynamicArray()
    for i in range(10):
        a.append(i)
    assert len(a) == 10
    assert a.to_list() == list(range(10))


def test_capacity_grows_and_shrinks():
    a = DynamicArray(range(100))
    assert a.capacity >= 100
    for _ in range(95):
        a.pop()
    assert a.capacity < 100
    assert a.to_list() == [0, 1, 2, 3, 4]


def test_getitem_setitem_negative():
    a = DynamicArray([1, 2, 3])
    assert a[-1] == 3
    a[0] = 10
    assert a[0] == 10


def test_index_error():
    a = DynamicArray([1])
    with pytest.raises(IndexError):
        a[5]
    with pytest.raises(IndexError):
        DynamicArray().pop()


def test_insert():
    a = DynamicArray([1, 3])
    a.insert(1, 2)
    a.insert(0, 0)
    a.insert(100, 4)
    assert a.to_list() == [0, 1, 2, 3, 4]


def test_pop_index():
    a = DynamicArray([1, 2, 3])
    assert a.pop(0) == 1
    assert a.to_list() == [2, 3]


def test_remove_and_contains():
    a = DynamicArray([1, 2, 3])
    a.remove(2)
    assert 2 not in a
    assert 3 in a
    with pytest.raises(ValueError):
        a.remove(42)


def test_index_method():
    a = DynamicArray(["a", "b"])
    assert a.index("b") == 1
    with pytest.raises(ValueError):
        a.index("z")


def test_eq_iter_repr_clear():
    a = DynamicArray([1, 2])
    assert a == DynamicArray([1, 2])
    assert a != DynamicArray([1])
    assert "DynamicArray" in repr(a)
    a.clear()
    assert len(a) == 0
