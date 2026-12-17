# Day 17：贪心区间调度

## 做法

- `max_activities(intervals)`：从 `(start, end)` 区间里选出最多互不重叠的区间。先按结束时间从早到晚排序，再依次扫描：只要当前区间的开始时间不早于上一个已选区间的结束时间，就选它。每次都选结束最早的可行区间，给后面留的时间最多，所以结果是最优的。
- 相接的区间（一个的 `end` 等于另一个的 `start`）不算冲突。
- `min_removals(intervals)`：总数减去最多能保留的个数，就是至少要删掉的区间数。

排序 O(n log n)，扫描 O(n)。

## 运行方法

```bash
python3 day-17/greedy_intervals.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
