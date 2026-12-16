# graph-mst-kruskal

Minimum (and maximum) spanning trees via Kruskal with union-find path compression and Prim with a binary heap. Built with Python for graph algorithms, solvers, and knowledge graphs, it is designed to run locally and be exercised entirely offline in tests.

## Problem

MSTs connect everything at minimum cost — networks, wiring, clustering backbones. This toolkit implements both classic algorithms with disconnected-graph handling.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Kruskal demo:

```bash
graph-mst-kruskal --json
```

3. Prim maximum ST:

```bash
graph-mst-kruskal --algorithm prim --maximum --json
```

## Architecture

Kruskal sorts edges and unions components (path compression + union by rank). Prim grows one tree with a lazy heap. Disconnected inputs report `connected: false` with the partial forest weight.

## Usage

```python
from graph_mst_kruskal import kruskal_mst

tree = kruskal_mst(nodes, edges)
print(tree["total_weight"])
```

CLI flags: optional positional `graph`, `--algorithm {kruskal,prim}`, `--maximum`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
