import pytest
from structures import Deque


def test_append_pop():
    d = Deque()
    d.append(1)
    d.append(2)
    d.appendleft(0)
    assert list(d) == [0, 1, 2]
    assert d.pop() == 2
    assert d.popleft() == 0
    assert list(d) == [1]


def test_empty_errors():
    d = Deque()
    assert d.is_empty()
    for op in (d.pop, d.popleft, d.peek, d.peekleft):
        with pytest.raises(IndexError):
            op()


def test_peek():
    d = Deque([1, 2, 3])
    assert d.peek() == 3
    assert d.peekleft() == 1
    assert len(d) == 3


def test_becomes_empty_and_reusable():
    d = Deque([1])
    d.pop()
    assert d.is_empty()
    d.appendleft(5)
    assert list(d) == [5]
    d.popleft()
    d.append(7)
    assert list(d) == [7]


def test_clear_repr():
    d = Deque([1, 2])
    assert "Deque" in repr(d)
    d.clear()
    assert len(d) == 0


def test_as_stack_and_queue():
    d = Deque()
    for i in range(5):
        d.append(i)
    assert [d.pop() for _ in range(5)] == [4, 3, 2, 1, 0]
    for i in range(5):
        d.append(i)
    assert [d.popleft() for _ in range(5)] == [0, 1, 2, 3, 4]
