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
| `structures/hash_table.py` | Хеш-таблица (`HashTable`) с цепочками и удвоением числа корзин |
| `structures/lru_cache.py` | LRU-кеш (`LRUCache`) на базе словаря и кольцевого двусвязного списка |
| `structures/graph.py` | Неориентированный граф (`Graph`), матрица смежности, чтение из файла и экспорт в DOT |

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

## Консольные примеры для Python 3.10 и новее

Выполняйте команды из корня проекта.

### Хеш-таблица

Запустите `python -m structures hash`. Ключи 1 и 9 попадут в одну корзину.
После удаления ключа 1 команда `get 9` вернёт 90.

```text
add 1 10
add 9 90
show
del 1
get 9
exit
```

### LRU-кеш

Запустите `python -m structures lru 2`. Чтение по ключу 1 обновит его
позицию. При добавлении ключа 3 кеш вытеснит запись с ключом 2.

```text
add 1 10
add 2 20
get 1
add 3 30
show
exit
```

### Граф

Создайте файл `graph.txt` в UTF-8. В первой строке перечислите вершины,
затем укажите по одному ребру на строку. Вершина D останется изолированной.

```text
A B C D
A C
B C
```

Команда `python -m structures graph graph.txt --dot graph.dot` покажет матрицу
смежности и сохранит граф для Graphviz. Чтобы вывести только матрицу,
опустите `--dot graph.dot`.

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
