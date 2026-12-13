# Day 13：动态规划

## 做法

- `coin_change(coins, amount)`：凑零钱。用数组 `dp` 记录每个金额最少需要几枚硬币，`dp[0] = 0`；对每个金额逐一尝试所有面额，取 `dp[金额 - 面额] + 1` 的最小值。凑不出来时返回 `-1`。时间复杂度为 O(amount × len(coins))。
- `climb_stairs(n)`：爬楼梯，每次走 1 级或 2 级。到第 i 级的方法数等于到第 i-1 级与第 i-2 级之和，只保留最后两个值即可，空间复杂度 O(1)。

动态规划的关键是把大问题拆成已经算过的小问题并保存结果，避免重复计算。

## 运行方法

```bash
python3 day-13/dynamic_programming.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
