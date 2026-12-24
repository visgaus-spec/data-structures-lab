import pytest

from structures import Graph, read_graph


def test_loop_isolated_vertex_and_repeated_edge():
    graph = Graph(["А", "Б", "В"])
    graph.add_edge("А", "Б")
    graph.add_edge("Б", "А")
    graph.add_edge("Б", "Б")
    assert graph.matrix == [[0, 1, 0], [1, 1, 0], [0, 0, 0]]
    assert list(graph.edges()) == [("А", "Б"), ("Б", "Б")]
    assert graph.to_dot().count("--") == 2
    assert '"В";' in graph.to_dot()


def test_unknown_endpoint_preserves_matrix():
    graph = Graph(["x"])
    with pytest.raises(ValueError):
        graph.add_edge("x", "y")
    assert graph.matrix == [[0]]


@pytest.mark.parametrize("names", [[], ["A", "A"], [""]])
def test_invalid_vertices(names):
    with pytest.raises(ValueError):
        Graph(names)


def test_read_and_save(tmp_path):
    source = tmp_path / "input.txt"
    source.write_text("Центр Юг Восток\n\nЮг Восток\n", encoding="utf-8-sig")
    graph = read_graph(source)
    target = tmp_path / "network.dot"
    graph.save_dot(target)
    assert target.read_text(encoding="utf-8").splitlines() == [
        "graph G {",
        '    "Центр";',
        '    "Юг";',
        '    "Восток";',
        '    "Юг" -- "Восток";',
        "}",
    ]


def test_escaped_labels():
    graph = Graph(['a"b', r"c\d"])
    graph.add_edge(*graph.vertices)
    assert r'"a\"b" -- "c\\d";' in graph.to_dot()


@pytest.mark.parametrize("edge", ["x", "y x z", "x z"])
def test_line_number(tmp_path, edge):
    path = tmp_path / "invalid.txt"
    path.write_text(f"x y\nx y\n{edge}", encoding="utf-8")
    with pytest.raises(ValueError, match="Строка 3"):
        read_graph(path)
