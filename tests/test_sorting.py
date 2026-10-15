import random
import pytest
from structures import bubble_sort, quick_sort

ALGOS = [bubble_sort, quick_sort]


@pytest.mark.parametrize("sort", ALGOS)
@pytest.mark.parametrize("data", [
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 3, 3, 3],
    [3, -1, 2, -1, 0, 3],
    [1, 2, 1, 2, 1, 2],
])
def test_fixed_cases(sort, data):
    assert sort(list(data)) == sorted(data)


@pytest.mark.parametrize("sort", ALGOS)
def test_random(sort):
    rng = random.Random(1)
    for _ in range(100):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 60))]
        assert sort(list(data)) == sorted(data)


@pytest.mark.parametrize("sort", ALGOS)
def test_in_place(sort):
    data = [3, 1, 2]
    result = sort(data)
    assert result is data
    assert data == [1, 2, 3]


@pytest.mark.parametrize("sort", ALGOS)
def test_strings_and_floats(sort):
    assert sort(["b", "c", "a"]) == ["a", "b", "c"]
    assert sort([2.5, -1.0, 0.0]) == [-1.0, 0.0, 2.5]


def test_quick_sort_large_sorted_no_recursion_error():
    data = list(range(20000))
    assert quick_sort(list(data)) == data
    assert quick_sort(data[::-1]) == data
