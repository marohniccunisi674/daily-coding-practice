"""Day 25: Minimum spanning tree (Kruskal's algorithm).

Given an undirected weighted graph as a list of (weight, u, v) edges and
the number of nodes (labelled 0..n-1), return (total_weight, chosen_edges)
for a minimum spanning tree. Raises ValueError if the graph is
disconnected (no spanning tree exists).
"""


def kruskal(n: int, edges: list) -> tuple:
    """Return (total weight, chosen edges) of a minimum spanning tree.

    Edges are (weight, u, v) with 0 <= u, v < n. Self-loops are ignored.
    Raises ValueError for out-of-range endpoints or a disconnected graph.
    """
    if n <= 0:
        raise ValueError("n must be positive")
    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    def union(a: int, b: int) -> bool:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True

    chosen = []
    total = 0
    for weight, u, v in sorted(edges):
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"endpoint out of range: {(weight, u, v)}")
        if u == v:
            continue  # a self-loop can never join two components
        if union(u, v):
            chosen.append((weight, u, v))
            total += weight
            if len(chosen) == n - 1:
                break

    if len(chosen) != n - 1:
        raise ValueError("graph is disconnected")
    return total, chosen


def _tests() -> None:
    # Classic example: cheapest way to connect all five nodes costs 13
    # (edges of weight 1, 2, 4 and 6).
    edges = [
        (1, 0, 1), (2, 0, 2), (3, 1, 2), (4, 1, 3),
        (5, 2, 3), (6, 2, 4), (7, 3, 4),
    ]
    total, chosen = kruskal(5, edges)
    assert total == 13, total
    assert len(chosen) == 4
    assert sum(w for w, _, _ in chosen) == total

    # Single node needs no edges; two nodes take the only edge,
    # and negative weights are fine for Kruskal.
    assert kruskal(1, []) == (0, [])
    assert kruskal(2, [(-3, 0, 1)]) == (-3, [(-3, 0, 1)])

    # Self-loops are ignored, even when cheapest.
    total, chosen = kruskal(2, [(-100, 0, 0), (5, 0, 1)])
    assert (total, chosen) == (5, [(5, 0, 1)])

    # Equal weights: any spanning tree of that weight is acceptable,
    # but it must still have n - 1 edges.
    total, chosen = kruskal(3, [(1, 0, 1), (1, 1, 2), (1, 0, 2)])
    assert total == 2 and len(chosen) == 2

    # Disconnected graphs and bad endpoints are rejected.
    for n, bad in ((3, [(1, 0, 1)]), (2, [(1, 0, 2)]), (0, [])):
        try:
            kruskal(n, bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for n={n}, edges={bad}")

    print("All tests passed.")
    print(f"kruskal(5, edges) = {kruskal(5, edges)}")


if __name__ == "__main__":
    _tests()
