"""Запуск демонстраций командой python -m structures."""

import argparse

from . import HashTable, LRUCache, read_graph


def interactive(store):
    table = isinstance(store, HashTable)
    lookup = store.find if table else store.find_by_key
    print("Команды — add ключ значение, get ключ, show, exit")
    if table:
        print("Для удаления введите del ключ")
    while True:
        try:
            match input("> ").split():
                case ["exit"]:
                    return
                case ["add", key, value]:
                    inserted = store.add(int(key), int(value))
                    print("Добавлено" if inserted else "Обновлено")
                case ["get", key]:
                    value = lookup(int(key))
                    print("Ключ отсутствует" if value is None else value)
                case ["del", key] if table:
                    print("Удалено" if store.remove(int(key)) else "Ключ отсутствует")
                case ["show"] if table:
                    for index, chain in enumerate(store.chains()):
                        print(index, chain)
                case ["show"]:
                    print("От свежих к старым", store.items())
                case _:
                    print("Проверьте команду и количество аргументов")
        except ValueError:
            print("Введите целые числа")
        except EOFError:
            return


def main():
    parser = argparse.ArgumentParser(description="Демонстрация структур данных")
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("hash", help="Хеш-таблица")
    cache = modes.add_parser("lru", help="LRU-кеш")
    cache.add_argument("capacity", type=int, help="Ёмкость кеша")
    graph = modes.add_parser("graph", help="Матрица смежности и экспорт в DOT")
    graph.add_argument("file", help="Файл с вершинами и рёбрами")
    graph.add_argument("--dot", help="Куда записать граф в формате DOT")
    args = parser.parse_args()
    try:
        if args.mode == "hash":
            interactive(HashTable())
        elif args.mode == "lru":
            interactive(LRUCache(args.capacity))
        else:
            network = read_graph(args.file)
            print(" ", *network.vertices)
            for vertex, row in zip(network.vertices, network.matrix):
                print(vertex, *row)
            if args.dot:
                network.save_dot(args.dot)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
