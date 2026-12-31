# Day 27：树状数组（Fenwick Tree）

## 做法

- 内部数组 `bit` 用 1 下标：`bit[i]` 管辖长度为 `i & -i`（最低位 1）的一段区间和。
- 单点更新 `add`：从 `i = index + 1` 起反复 `i += i & -i`，沿途更新所有覆盖该位置的区间。
- 前缀和 `prefix_sum`：从 `i = index + 1` 起反复 `i -= i & -i`，把不重叠的几段拼起来；区间和用两个前缀和相减。
- 建树、更新、查询均为 O(log n) 量级（建树逐个插入为 O(n log n)）；下标越界抛 `IndexError`，`left > right` 抛 `ValueError`。

## 运行方法

```bash
python3 day-27/fenwick_tree.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
