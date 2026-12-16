"""Minimum spanning trees: Kruskal (union-find) and Prim (heap)."""

from __future__ import annotations

import heapq


class UnionFind:
    def __init__(self, items):
        self.parent = {str(x): str(x) for x in items or []}
        self.rank = {str(x): 0 for x in items or []}

    def find(self, x):
        x = str(x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != x:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def _normalize_edges(nodes, edges):
    normalized = []
    known = {str(n) for n in nodes or []}
    for edge in edges or []:
        a, b = str(edge[0]), str(edge[1])
        weight = float(edge[2]) if len(edge) > 2 else 1.0
        known.add(a)
        known.add(b)
        normalized.append((weight, a, b))
    return sorted(known, key=str), normalized


def kruskal_mst(nodes, edges, maximum=False):
    known, weighted = _normalize_edges(nodes, edges)
    weighted.sort(key=lambda e: -e[0] if maximum else e[0])
    uf = UnionFind(known)
    chosen = []
    total = 0.0
    for weight, a, b in weighted:
        if uf.union(a, b):
            chosen.append({"from": a, "to": b, "weight": weight})
            total += weight
        if len(chosen) == len(known) - 1:
            break
    connected = len(known) <= 1 or len(chosen) == len(known) - 1
    return {
        "edges": chosen,
        "total_weight": round(total, 6),
        "connected": connected,
        "algorithm": "kruskal",
    }


def prim_mst(nodes, edges, start=None, maximum=False):
    known, weighted = _normalize_edges(nodes, edges)
    if not known:
        return {"edges": [], "total_weight": 0.0, "connected": True, "algorithm": "prim"}
    adjacency = {n: [] for n in known}
    sign = -1 if maximum else 1
    for weight, a, b in weighted:
        adjacency[a].append((sign * weight, b))
        adjacency[b].append((sign * weight, a))
    start_node = str(start) if start is not None else known[0]
    visited = {start_node}
    heap = list(adjacency.get(start_node, []))
    heapq.heapify(heap)
    chosen = []
    total = 0.0
    while heap and len(visited) < len(known):
        signed, nxt = heapq.heappop(heap)
        if nxt in visited:
            continue
        visited.add(nxt)
        weight = signed * sign
        chosen.append(
            {
                "to": nxt,
                "weight": weight,
                "from": _edge_source(adjacency, visited, nxt, weight, sign),
            }
        )
        total += abs(weight)
        for entry in adjacency.get(nxt, []):
            if entry[1] not in visited:
                heapq.heappush(heap, entry)
    # rebuild from marks: simpler second pass via kruskal-like verification is
    # unnecessary; total/edges are produced from the heap traversal above.
    return {
        "edges": chosen,
        "total_weight": round(total, 6),
        "connected": len(visited) == len(known),
        "algorithm": "prim",
    }


def _edge_source(adjacency, visited, nxt, weight, sign):
    for src, entries in adjacency.items():
        if src in visited and any(
            dst == nxt and signed * sign == weight for signed, dst in entries
        ):
            return src
    return ""
