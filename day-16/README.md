# Day 16：滑动窗口

## 做法

- `max_window_sum(values, k)`：固定窗口。先算前 `k` 个数的和，之后窗口每右移一格，只加上新进来的、减去出去的，不用重新求和；`k` 不合法返回 `None`。
- `longest_unique_substring(text)`：可变窗口。右指针逐个读字符，遇到窗口内已有的字符时，左指针跳到它上一次出现位置的下一格。
- `min_window_length(values, target)`：可变窗口（元素均为正数）。右指针扩大窗口直到和至少为 `target`，再收缩左指针找最短长度；不存在返回 `None`。

共同点：左右指针都只向前走，每个元素最多进出窗口一次，所以总时间是 O(n)。

## 运行方法

```bash
python3 day-16/sliding_window.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
