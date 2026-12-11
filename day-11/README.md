# Day 11：哈希表

## 做法

- `HashTable`：用链地址法实现的哈希表，每个桶存一个键值对列表。
- `_index(key)`：桶下标是 `hash(key) % capacity`，不同的键可能落在同一个桶里。
- `put(key, value)`：键已存在时更新值，不增加长度；新键挂到对应桶的链尾。
- `get(key, default=None)`：在对应桶的链上找键，没找到返回 `default`。
- `delete(key)`：删除键，成功返回 `True`，键不存在返回 `False`。
- `__contains__` / `__len__` / `keys()`：`in` 运算符、表里键值对数量、所有键。
- `_resize()`：装填因子（元素数 / 容量）超过 0.75 时容量翻倍，把所有键值对重新哈希到新桶里，保证查找平均是常数时间。

## 运行方法

```bash
python3 day-11/hash_table.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
