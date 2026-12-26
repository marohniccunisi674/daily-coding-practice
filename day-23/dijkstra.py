"""Day 23: Dijkstra shortest paths with a binary heap."""

import heapq
from collections import defaultdict


def dijkstra(edges, start):
    """Return {node: shortest distance from start} for non-negative weights.

    edges: iterable of (u, v, weight) directed edges.
    Unreachable nodes are omitted.
    """
    graph = defaultdict(list)
    for u, v, w in edges:
        if w < 0:
            raise ValueError("Dijkstra requires non-negative weights")
        graph[u].append((v, w))

    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float("inf")):
            continue  # stale entry; a shorter path was already settled
        for v, w in graph[u]:
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


def _test():
    edges = [
        ("A", "B", 4), ("A", "C", 2), ("C", "B", 1),
        ("B", "D", 5), ("C", "D", 8), ("C", "E", 10),
        ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
    ]
    assert dijkstra(edges, "A") == {
        "A": 0, "B": 3, "C": 2, "D": 8, "E": 10, "F": 13,
    }
    assert dijkstra([], "X") == {"X": 0}
    assert dijkstra([("A", "B", 1)], "B") == {"B": 0}  # A unreachable
    try:
        dijkstra([("A", "B", -1)], "A")
    except ValueError:
        pass
    else:
        raise AssertionError("negative weight should raise")
    print("All tests passed.")


if __name__ == "__main__":
    _test()
    demo = [("A", "B", 4), ("A", "C", 2), ("C", "B", 1), ("B", "D", 5)]
    print(dijkstra(demo, "A"))
