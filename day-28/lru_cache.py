"""Day 28: LRU cache (hash map + doubly linked list), O(1) get/put."""


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """Least-recently-used cache. get returns -1 when the key is absent."""

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._map = {}
        # Sentinels: head.next is most recent, tail.prev is least recent.
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _detach(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node: _Node) -> None:
        node.next = self._head.next
        node.prev = self._head
        self._head.next.prev = node
        self._head.next = node

    def get(self, key):
        node = self._map.get(key)
        if node is None:
            return -1
        self._detach(node)
        self._push_front(node)
        return node.value

    def put(self, key, value) -> None:
        node = self._map.get(key)
        if node is not None:
            node.value = value
            self._detach(node)
            self._push_front(node)
            return
        if len(self._map) >= self.capacity:
            lru = self._tail.prev
            self._detach(lru)
            del self._map[lru.key]
        node = _Node(key, value)
        self._map[key] = node
        self._push_front(node)


def _test() -> None:
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1          # 1 becomes most recent
    cache.put(3, 3)                   # evicts 2
    assert cache.get(2) == -1
    cache.put(4, 4)                   # evicts 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4

    cache.put(3, 30)                  # update in place, refreshes recency
    cache.put(5, 5)                   # evicts 4, not 3
    assert cache.get(4) == -1
    assert cache.get(3) == 30

    one = LRUCache(1)
    one.put("a", 1)
    one.put("b", 2)
    assert one.get("a") == -1
    assert one.get("b") == 2

    try:
        LRUCache(0)
    except ValueError:
        pass
    else:
        raise AssertionError("capacity 0 should raise ValueError")


if __name__ == "__main__":
    _test()
    print("All tests passed.")
    demo = LRUCache(2)
    demo.put(1, 1)
    demo.put(2, 2)
    print("get(1) =", demo.get(1))
    demo.put(3, 3)
    print("get(2) after eviction =", demo.get(2))
