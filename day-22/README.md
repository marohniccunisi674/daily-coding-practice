# Day 22：单调栈

## 做法

- `next_greater_element(nums)`：每个元素右边第一个比它大的值，没有则为 -1。
- `daily_temperatures(temps)`：每天要等几天才有更暖的一天，没有则为 0。
- 共同做法：维护一个单调递减的下标栈。从左往右扫描，当前值比栈顶对应的值大时，栈顶元素的答案就是当前值，弹出栈顶继续比较；然后把当前下标入栈。每个下标最多入栈、出栈各一次，整体 O(n)。

## 运行方法

```bash
python3 day-22/monotonic_stack.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
