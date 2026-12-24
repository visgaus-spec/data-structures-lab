"""Неориентированный граф с матрицей смежности и экспортом в Graphviz."""

from pathlib import Path


def _quote(label):
    escaped = label.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


class Graph:
    def __init__(self, vertices):
        self.vertices = tuple(vertices)
        if not self.vertices:
            raise ValueError("Нужна хотя бы одна вершина")
        self._positions = {}
        for index, name in enumerate(self.vertices):
            if not isinstance(name, str) or not name or not name.isprintable():
                raise ValueError("Ожидается непустое печатное имя вершины")
            if name in self._positions:
                raise ValueError(f"Повторяется имя вершины {name!r}")
            self._positions[name] = index
        self._rows = [bytearray(self.size) for _ in self.vertices]

    @property
    def size(self):
        return len(self.vertices)

    @property
    def matrix(self):
        """Копия матрицы, которую можно менять независимо от графа."""
        return [list(row) for row in self._rows]

    def _position(self, name):
        try:
            return self._positions[name]
        except KeyError:
            raise ValueError(f"Неизвестная вершина {name!r}") from None

    def add_edge(self, start, end):
        row, column = self._position(start), self._position(end)
        self._rows[row][column] = self._rows[column][row] = 1

    def edges(self):
        # Нижний треугольник повторяет верхний. На диагонали находятся петли.
        for i, row in enumerate(self._rows):
            for j in range(i, self.size):
                if row[j]:
                    yield self.vertices[i], self.vertices[j]

    def to_dot(self):
        nodes = [f"    {_quote(name)};" for name in self.vertices]
        edges = [f"    {_quote(a)} -- {_quote(b)};" for a, b in self.edges()]
        return "\n".join(["graph G {", *nodes, *edges, "}"])

    def save_dot(self, filename):
        Path(filename).write_text(self.to_dot() + "\n", encoding="utf-8")


def read_graph(filename):
    """Первая строка содержит имена вершин, следующие — пары концов рёбер."""
    with Path(filename).open(encoding="utf-8-sig") as stream:
        graph = Graph(stream.readline().split())
        for number, line in enumerate(stream, start=2):
            names = line.split()
            if not names:
                continue
            if len(names) != 2:
                raise ValueError(f"Строка {number} должна содержать две вершины")
            try:
                graph.add_edge(*names)
            except ValueError as error:
                raise ValueError(f"Строка {number}. {error}") from error
    return graph
