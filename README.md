# Структуры данных и сортировки (Python)

Лабораторная работа: реализация структур данных и алгоритмов сортировки с нуля, тесты и CI.

## Что реализовано

| Модуль | Содержимое |
|---|---|
| `structures/dynamic_array.py` | Динамический массив (`DynamicArray`) с ростом/сжатием ёмкости |
| `structures/linked_list.py` | Односвязный список (`LinkedList`) |
| `structures/deque.py` | Дек (`Deque`) на двусвязном списке |
| `structures/avl_tree.py` | АВЛ-дерево (`AVLTree`): вставка, удаление, поиск, повороты |
| `structures/sorting.py` | `bubble_sort` (пузырьком) и `quick_sort` (быстрая) |

## Запуск

```bash
pip install -r requirements.txt
pytest -v
```

## Пример

```python
from structures import DynamicArray, AVLTree, quick_sort

a = DynamicArray([5, 2, 9])
a.append(1)
print(quick_sort(a.to_list()))   # [1, 2, 5, 9]

t = AVLTree([3, 1, 2])
print(t.inorder(), t.height)     # [1, 2, 3] 2
```

## CI

GitHub Actions (`.github/workflows/ci.yml`) запускает `pytest` на Python 3.10 / 3.11 / 3.12
при каждом push и pull request.

## Сложность

| Операция | Массив | Список | Дек | АВЛ |
|---|---|---|---|---|
| Доступ по индексу | O(1) | O(n) | - | - |
| Добавление в конец | O(1) амортиз. | O(n)* | O(1) | - |
| Добавление в начало | O(n) | O(1) | O(1) | - |
| Поиск | O(n) | O(n) | - | O(log n) |
| Вставка/удаление | - | - | - | O(log n) |

\* в этой реализации у списка нет указателя на хвост.

Сортировки: пузырёк O(n²) (лучший случай O(n)), быстрая в среднем O(n log n).
