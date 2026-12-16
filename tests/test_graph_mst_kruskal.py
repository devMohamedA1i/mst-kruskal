import json

from graph_mst_kruskal import kruskal_mst, prim_mst
from graph_mst_kruskal.cli import main

NODES = ["a", "b", "c", "d"]
EDGES = [["a", "b", 1], ["b", "c", 2], ["a", "c", 3], ["c", "d", 1], ["b", "d", 4]]


def test_kruskal_and_prim_agree():
    kruskal = kruskal_mst(NODES, EDGES)
    prim = prim_mst(NODES, EDGES)
    assert kruskal["connected"] is True
    assert kruskal["total_weight"] == 4.0
    assert prim["total_weight"] == kruskal["total_weight"]
    assert len(prim["edges"]) == 3


def test_maximum_spanning_tree():
    best = kruskal_mst(NODES, EDGES, maximum=True)
    assert best["total_weight"] == 9.0


def test_cli(capsys):
    assert main(["--algorithm", "prim", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["total_weight"] == 4.0
