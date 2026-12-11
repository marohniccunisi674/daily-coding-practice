"""Day 11: hash table.

用链地址法实现一个简单的哈希表：每个桶存一个键值对列表，
不同的键算到同一个桶里就挂在同一条链上。
装填因子超过 0.75 时容量翻倍并重新哈希，保证查找平均是常数时间。
"""

from __future__ import annotations


class HashTable:
    """哈希表：put、get、delete、查找和扩容。"""

    def __init__(self, capacity: int = 8) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._buckets: list[list[tuple[object, object]]] = [
            [] for _ in range(capacity)
        ]
        self._size = 0

    def _index(self, key: object) -> int:
        """键的桶下标：哈希值对容量取模。"""
        return hash(key) % self._capacity

    def put(self, key: object, value: object) -> None:
        """存入键值对；键已存在时更新值，不增加长度。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / self._capacity > 0.75:
            self._resize()

    def get(self, key: object, default: object = None) -> object:
        """取键对应的值；键不存在返回 default（默认 None）。"""
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    def delete(self, key: object) -> bool:
        """删除键，成功返回 True；键不存在返回 False。"""
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key: object) -> bool:
        """in 运算符：键是否在表里。"""
        return any(k == key for k, _ in self._buckets[self._index(key)])

    def __len__(self) -> int:
        """表里键值对的数量。"""
        return self._size

    def keys(self) -> list[object]:
        """所有键，按桶的顺序返回。"""
        return [k for bucket in self._buckets for k, _ in bucket]

    def _resize(self) -> None:
        """容量翻倍，把所有键值对重新哈希到新桶里。"""
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


if __name__ == "__main__":
    table = HashTable()
    assert len(table) == 0
    assert table.get("missing") is None
    assert table.get("missing", "default") == "default"
    assert "missing" not in table

    table.put("apple", 3)
    table.put("banana", 5)
    assert table.get("apple") == 3
    assert table.get("banana") == 5
    assert len(table) == 2
    assert "apple" in table

    table.put("apple", 4)  # 更新已存在的键，不增加长度
    assert table.get("apple") == 4
    assert len(table) == 2

    # 1 和 9 在容量为 8 时落在同一个桶里，验证链地址法能处理冲突
    table.put(1, "one")
    table.put(9, "nine")
    assert table.get(1) == "one"
    assert table.get(9) == "nine"

    assert table.delete("banana") is True
    assert table.get("banana") is None
    assert "banana" not in table
    assert table.delete("banana") is False  # 重复删除返回 False

    # 插入足够多的键触发扩容，扩容后所有键仍能查到
    for i in range(20):
        table.put(f"key{i}", i)
    assert len(table) == 23
    assert table.get("apple") == 4
    assert table.get(9) == "nine"
    assert table.get("key19") == 19
    assert set(table.keys()) == {
        "apple", 1, 9, *[f"key{i}" for i in range(20)],
    }

    print("All tests passed.")
    print("keys:", table.keys())
    print("apple:", table.get("apple"))
    print("size:", len(table))
