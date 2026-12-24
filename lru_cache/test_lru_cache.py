import pytest

from .lru_cache import LRUCache


def test_access_and_miss():
    cache = LRUCache(3)
    for key in range(3):
        assert cache.add(key, key * 10)
    assert cache.find_by_key(0) == 0
    assert cache.find_by_key(5) is None
    assert cache.items() == [(0, 0), (2, 20), (1, 10)]
    cache.add(-1, 4)
    assert cache.find_by_key(1) is None
    assert len(cache) == 3


def test_update_counts_as_access():
    cache = LRUCache(2)
    cache.add(5, 7)
    cache.add(6, 8)
    assert not cache.add(5, 11)
    cache.add(8, 12)
    assert cache.items() == [(8, 12), (5, 11)]


def test_only_one_slot():
    cache = LRUCache(1)
    for key in range(10):
        cache.add(key, -key)
        assert cache.find_by_key(key) == -key
        assert cache.items() == [(key, -key)]


@pytest.mark.parametrize(
    "limit, error", [(0, ValueError), (-3, ValueError), (True, TypeError)]
)
def test_capacity(limit, error):
    with pytest.raises(error):
        LRUCache(limit)


def test_invalid_update_does_not_evict():
    cache = LRUCache(1)
    cache.add(1, 3)
    with pytest.raises(TypeError):
        cache.add(2, False)
    assert cache.items() == [(1, 3)]
