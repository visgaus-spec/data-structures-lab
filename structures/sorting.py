"""Сортировка пузырьком и быстрая сортировка (обе на месте)."""


def bubble_sort(arr):
    """Пузырьковая сортировка. O(n^2), с ранним выходом, если обменов не было."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def quick_sort(arr):
    """Быстрая сортировка (схема Хоара, опорный элемент - медиана трёх).
    В среднем O(n log n). Рекурсия идёт по меньшей части, глубина O(log n)."""
    _quick_sort(arr, 0, len(arr) - 1)
    return arr


def _median_of_three(arr, lo, hi):
    mid = (lo + hi) // 2
    a, b, c = arr[lo], arr[mid], arr[hi]
    if (a <= b <= c) or (c <= b <= a):
        return b
    if (b <= a <= c) or (c <= a <= b):
        return a
    return c


def _partition(arr, lo, hi):
    pivot = _median_of_three(arr, lo, hi)
    i, j = lo - 1, hi + 1
    while True:
        i += 1
        while arr[i] < pivot:
            i += 1
        j -= 1
        while arr[j] > pivot:
            j -= 1
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]


def _quick_sort(arr, lo, hi):
    while lo < hi:
        p = _partition(arr, lo, hi)
        if p - lo < hi - p:
            _quick_sort(arr, lo, p)
            lo = p + 1
        else:
            _quick_sort(arr, p + 1, hi)
            hi = p
