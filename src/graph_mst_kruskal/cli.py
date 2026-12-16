"""CLI for graph-mst-kruskal."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import kruskal_mst, prim_mst


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-mst-kruskal", description="Minimum spanning trees via Kruskal/Prim."
    )
    p.add_argument("graph", nargs="?", type=Path, default=None)
    p.add_argument("--algorithm", choices=["kruskal", "prim"], default="kruskal")
    p.add_argument("--maximum", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.graph:
            data = json.loads(args.graph.read_text(encoding="utf-8"))
            nodes, edges = data.get("nodes", []), data.get("edges", [])
        else:
            nodes = ["a", "b", "c", "d"]
            edges = [["a", "b", 1], ["b", "c", 2], ["a", "c", 3], ["c", "d", 1], ["b", "d", 4]]
        fn = kruskal_mst if args.algorithm == "kruskal" else prim_mst
        result = fn(nodes, edges, maximum=args.maximum)
        print(
            json.dumps(result, indent=2)
            if args.json
            else f"total={result['total_weight']} edges={len(result['edges'])}"
        )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
