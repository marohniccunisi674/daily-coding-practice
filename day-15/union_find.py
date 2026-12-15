"""Day 15: union-find.

用并查集（Union-Find）管理若干不相交的集合：
find 找一个元素所在集合的代表，union 把两个集合合并。
路径压缩 + 按大小合并，让操作平均接近常数时间。
"""

from __future__ import annotations


class UnionFind:
    """并查集：find、union、connected 和集合个数。"""

    def __init__(self, elements: list[object] | None = None) -> None:
        self._parent: dict[object, object] = {}
        self._size: dict[object, int] = {}
        self._count = 0
        for element in elements or []:
            self.add(element)

    def add(self, element: object) -> None:
        """加一个新元素，自成一个集合；已存在时什么都不做。"""
        if element not in self._parent:
            self._parent[element] = element
            self._size[element] = 1
            self._count += 1

    def find(self, element: object) -> object | None:
        """找元素所在集合的代表；元素不存在返回 None。"""
        if element not in self._parent:
            return None
        root = element
        while self._parent[root] != root:
            root = self._parent[root]
        # 路径压缩：把沿途节点直接挂到根下
        while self._parent[element] != root:
            self._parent[element], element = root, self._parent[element]
        return root

    def union(self, a: object, b: object) -> bool:
        """合并 a、b 所在的集合；已经在同一集合返回 False。"""
        self.add(a)
        self.add(b)
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        # 按大小合并：小集合挂到大集合下
        if self._size[root_a] < self._size[root_b]:
            root_a, root_b = root_b, root_a
        self._parent[root_b] = root_a
        self._size[root_a] += self._size[root_b]
        self._count -= 1
        return True

    def connected(self, a: object, b: object) -> bool:
        """a、b 是否在同一个集合里。"""
        if a not in self._parent or b not in self._parent:
            return False
        return self.find(a) == self.find(b)

    def count(self) -> int:
        """当前集合的个数。"""
        return self._count


if __name__ == "__main__":
    uf = UnionFind([1, 2, 3, 4, 5])
    assert uf.count() == 5
    assert uf.find(1) == 1
    assert uf.find("missing") is None
    assert not uf.connected(1, 2)
    assert not uf.connected(1, "missing")

    assert uf.union(1, 2) is True
    assert uf.union(3, 4) is True
    assert uf.count() == 3
    assert uf.connected(1, 2)
    assert uf.connected(3, 4)
    assert not uf.connected(1, 3)

    assert uf.union(1, 2) is False  # 已经在同一集合
    assert uf.count() == 3

    assert uf.union(2, 3) is True
    assert uf.count() == 2
    assert uf.connected(1, 4)
    assert not uf.connected(1, 5)

    uf.add(5)  # 重复添加不改变集合个数
    assert uf.count() == 2

    assert uf.union(4, 6) is True  # 新元素自动加入
    assert uf.connected(1, 6)
    assert uf.count() == 2

    print("All tests passed.")
    print("count:", uf.count())
    print("1 connected to 6:", uf.connected(1, 6))
    print("1 connected to 5:", uf.connected(1, 5))
