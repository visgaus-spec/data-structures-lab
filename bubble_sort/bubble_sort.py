"""Сортировка пузырьком на месте."""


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
