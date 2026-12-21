# Day 18：前缀和

## 做法

- `build_prefix(nums)`：构造前缀和数组，`prefix[i]` 是 `nums[:i]` 的和，`prefix[0] = 0`。构造 O(n)。
- `range_sum(prefix, left, right)`：区间 `[left, right]`（含两端）的和等于 `prefix[right + 1] - prefix[left]`，一次减法即可，查询 O(1)。
- `count_subarrays_with_sum(nums, target)`：从左到右累加运行和，用哈希表记录每个前缀和出现过的次数。若当前运行和减去 `target` 之前出现过，就说明中间那段子数组的和恰好是 `target`。整体 O(n)。

## 运行方法

```bash
python3 day-18/prefix_sum.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
