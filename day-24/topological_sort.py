"""Day 24: Topological sort (Kahn's algorithm).

Given a directed graph as an adjacency dict, return an ordering of the
nodes such that every edge u -> v has u before v. Raises ValueError if
the graph contains a cycle (no such ordering exists).
"""

from collections import deque


def topological_sort(graph: dict) -> list:
    """Return a topological ordering of `graph` (adjacency dict).

    Nodes that appear only as neighbours are included too.
    Raises ValueError if the graph has a cycle.
    """
    indegree = {node: 0 for node in graph}
    for neighbours in graph.values():
        for v in neighbours:
            indegree.setdefault(v, 0)
            indegree[v] += 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for v in graph.get(node, []):
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


def _is_valid_order(graph: dict, order: list) -> bool:
    pos = {node: i for i, node in enumerate(order)}
    nodes = set(graph) | {v for vs in graph.values() for v in vs}
    if set(order) != nodes or len(order) != len(nodes):
        return False
    return all(pos[u] < pos[v] for u, vs in graph.items() for v in vs)


def _tests() -> None:
    # Course prerequisites: take basics before advanced topics.
    courses = {
        "math": ["algorithms"],
        "programming": ["algorithms", "data-structures"],
        "data-structures": ["algorithms"],
        "algorithms": [],
    }
    assert _is_valid_order(courses, topological_sort(courses))

    # Diamond shape.
    diamond = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    order = topological_sort(diamond)
    assert order[0] == "a" and order[-1] == "d"
    assert _is_valid_order(diamond, order)

    # Neighbour-only node is included.
    assert topological_sort({"a": ["b"]}) == ["a", "b"]

    # Empty and single-node graphs.
    assert topological_sort({}) == []
    assert topological_sort({"x": []}) == ["x"]

    # Cycles are rejected, including a self-loop.
    for cyclic in ({"a": ["b"], "b": ["a"]}, {"a": ["a"]}):
        try:
            topological_sort(cyclic)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {cyclic}")

    print("All tests passed.")
    print(f"topological_sort(courses) = {topological_sort(courses)}")


if __name__ == "__main__":
    _tests()
