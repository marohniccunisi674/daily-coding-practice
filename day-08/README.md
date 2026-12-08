# Day 8：递归

## 做法

- `factorial(n)`：递归求阶乘，基准情形是 `n <= 1` 返回 1，否则返回 `n * factorial(n - 1)`；负数抛出 `ValueError`。
- `fibonacci(n)`：递归求第 n 个斐波那契数，用 `functools.lru_cache` 缓存避免重复计算。
- `recursive_sum(nums)`：递归求列表元素之和，空列表为 0，否则返回首元素加剩余列表之和。

## 运行方法

```bash
python3 day-08/recursion.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
