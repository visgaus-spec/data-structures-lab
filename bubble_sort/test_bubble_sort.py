import random
import pytest
from .bubble_sort import bubble_sort


@pytest.mark.parametrize(
    "data",
    [
        [],
        [1],
        [2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [3, -1, 2, -1, 0, 3],
        [1, 2, 1, 2, 1, 2],
    ],
)
def test_fixed_cases(data):
    assert bubble_sort(list(data)) == sorted(data)


def test_random():
    rng = random.Random(1)
    for _ in range(100):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 60))]
        assert bubble_sort(list(data)) == sorted(data)


def test_in_place():
    data = [3, 1, 2]
    result = bubble_sort(data)
    assert result is data
    assert data == [1, 2, 3]


def test_strings_and_floats():
    assert bubble_sort(["b", "c", "a"]) == ["a", "b", "c"]
    assert bubble_sort([2.5, -1.0, 0.0]) == [-1.0, 0.0, 2.5]
