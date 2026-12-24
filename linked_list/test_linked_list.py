import pytest
from .linked_list import LinkedList


def test_push_and_iterate():
    l = LinkedList()
    l.push_back(2)
    l.push_back(3)
    l.push_front(1)
    assert l.to_list() == [1, 2, 3]
    assert len(l) == 3


def test_getitem_setitem():
    l = LinkedList([1, 2, 3])
    assert l[0] == 1 and l[-1] == 3
    l[1] = 20
    assert l.to_list() == [1, 20, 3]
    with pytest.raises(IndexError):
        l[3]


def test_insert():
    l = LinkedList([1, 3])
    l.insert(1, 2)
    l.insert(0, 0)
    l.insert(99, 4)
    assert l.to_list() == [0, 1, 2, 3, 4]


def test_pop_front_back():
    l = LinkedList([1, 2, 3])
    assert l.pop_front() == 1
    assert l.pop_back() == 3
    assert l.pop_back() == 2
    assert len(l) == 0
    with pytest.raises(IndexError):
        l.pop_front()
    with pytest.raises(IndexError):
        l.pop_back()


def test_remove():
    l = LinkedList([1, 2, 3, 2])
    l.remove(2)
    assert l.to_list() == [1, 3, 2]
    l.remove(1)
    assert l.to_list() == [3, 2]
    with pytest.raises(ValueError):
        l.remove(99)


def test_find_contains():
    l = LinkedList(["a", "b"])
    assert l.find("b") == 1
    assert l.find("z") == -1
    assert "a" in l


def test_reverse():
    l = LinkedList([1, 2, 3, 4])
    l.reverse()
    assert l.to_list() == [4, 3, 2, 1]
    e = LinkedList()
    e.reverse()
    assert e.to_list() == []
