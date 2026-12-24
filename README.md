# Алгоритмы и структуры данных на Python

Каждая из девяти лабораторных работ находится в отдельной папке.
В ней лежат реализация и тесты. Нажмите на название работы, чтобы открыть папку.

| Лабораторная работа | Реализация | Проверка | Что изучаем |
|---|---|---|---|
| [Динамический массив](dynamic_array/) | [dynamic_array.py](dynamic_array/dynamic_array.py) | [Тесты](dynamic_array/test_dynamic_array.py) | Увеличение и уменьшение ёмкости, вставка и удаление по индексу |
| [Односвязный список](linked_list/) | [linked_list.py](linked_list/linked_list.py) | [Тесты](linked_list/test_linked_list.py) | Вставка, поиск, удаление и разворот списка |
| [Дек](deque/) | [deque.py](deque/deque.py) | [Тесты](deque/test_deque.py) | Двусторонняя очередь на двусвязном списке |
| [АВЛ-дерево](avl_tree/) | [avl_tree.py](avl_tree/avl_tree.py) | [Тесты](avl_tree/test_avl_tree.py) | Вставка, удаление, повороты и проверка баланса |
| [Хеш-таблица](hash_table/) | [hash_table.py](hash_table/hash_table.py) | [Тесты](hash_table/test_hash_table.py) | Цепочки для разрешения коллизий и расширение таблицы |
| [LRU-кеш](lru_cache/) | [lru_cache.py](lru_cache/lru_cache.py) | [Тесты](lru_cache/test_lru_cache.py) | Вытеснение записи, к которой дольше всего не обращались |
| [Неориентированный граф](graph/) | [graph.py](graph/graph.py) | [Тесты](graph/test_graph.py) | Матрица смежности, чтение из файла и экспорт в DOT |
| [Сортировка пузырьком](bubble_sort/) | [bubble_sort.py](bubble_sort/bubble_sort.py) | [Тесты](bubble_sort/test_bubble_sort.py) | Досрочный выход, если за проход не было обменов |
| [Быстрая сортировка](quick_sort/) | [quick_sort.py](quick_sort/quick_sort.py) | [Тесты](quick_sort/test_quick_sort.py) | Разбиение Хоара с выбором медианы трёх элементов |

## Запуск тестов

Из корня проекта на Python 3.10 или новее выполните

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

Чтобы проверить только одну работу, передайте имя её папки. Например, для быстрой сортировки выполните `python -m pytest quick_sort -v`.

## Использование в Python

```python
from dynamic_array import DynamicArray
from quick_sort import quick_sort
from avl_tree import AVLTree

a = DynamicArray([5, 2, 9])
a.append(1)
print(quick_sort(a.to_list()))   # [1, 2, 5, 9]

t = AVLTree([3, 1, 2])
print(t.inorder(), t.height)     # [1, 2, 3] 2
```

Пакет `structures` сохраняет прежние импорты и консольные команды.
Код алгоритмов находится в папках лабораторных.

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

В [примере](graph/graph.txt) первая строка задаёт вершины, следующие строки задают рёбра. Вершина D изолирована.

```bash
python -m structures graph graph/graph.txt --dot graph.dot
```

Команда выведет матрицу смежности и запишет граф в формате DOT.
Для вывода одной матрицы опустите `--dot graph.dot`.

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
