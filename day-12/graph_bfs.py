"""Day 12: Graph breadth-first search (BFS).

BFS explores a graph level by level using a queue. Because every edge
has the same cost, the first time BFS reaches a node it has found a
shortest path (in number of edges) from the start node.
"""

from collections import deque


def bfs_order(graph, start):
    """Return nodes in the order BFS first visits them from `start`."""
    if start not in graph:
        return []
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def shortest_path(graph, start, goal):
    """Return a shortest path from `start` to `goal`, or None if unreachable."""
    if start not in graph or goal not in graph:
        return None
    if start == goal:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                if neighbor == goal:
                    path = [goal]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return path[::-1]
                queue.append(neighbor)
    return None


def distances(graph, start):
    """Return {node: edge distance from start} for every reachable node."""
    if start not in graph:
        return {}
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # isolated node
    }

    assert bfs_order(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs_order(graph, "G") == ["G"]
    assert bfs_order(graph, "Z") == []

    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None
    assert shortest_path(graph, "A", "Z") is None

    assert distances(graph, "A") == {
        "A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 2,
    }
    assert distances(graph, "Z") == {}

    print("All tests passed.")
    print("BFS order from A:", bfs_order(graph, "A"))
    print("Shortest path A -> F:", shortest_path(graph, "A", "F"))
    print("Distances from A:", distances(graph, "A"))
