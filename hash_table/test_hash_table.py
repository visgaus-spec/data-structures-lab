import pytest

from .hash_table import HashTable


def test_chain_and_update():
    table = HashTable()
    for key in (-1, 7, 15):
        assert table.add(key, key * 2)
    assert not table.add(7, 0)
    assert len(table) == 3
    assert table.find(7) == 0
    assert table.chains()[7] == [(15, 30), (7, 0), (-1, -2)]


@pytest.mark.parametrize("removed", [-1, 7, 15])
def test_unlink_any_position(removed):
    table = HashTable()
    keys = {-1, 7, 15}
    for key in sorted(keys):
        table.add(key, -key)
    assert table.remove(removed)
    assert not table.remove(removed)
    assert table.find(removed) is None
    assert len(table) == 2
    for key in keys - {removed}:
        assert table.find(key) == -key


def test_growing_preserves_collisions():
    table = HashTable()
    for key in range(80):
        table.add(key * 8, key)
    assert table.capacity >= 80
    assert len(table) == 80
    assert [table.find(i * 8) for i in range(80)] == list(range(80))


@pytest.mark.parametrize("args", [(True, 1), (3, None), (1.5, 0)])
def test_bad_entry(args):
    table = HashTable()
    with pytest.raises(TypeError):
        table.add(*args)
    assert not len(table)
