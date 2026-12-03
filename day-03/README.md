# Day 3：素数判断

## 做法

- `is_prime(n)`：用 6k ± 1 试除法判断单个整数是否为素数。
  大于 3 的素数一定形如 6k ± 1，因此只需试除 5, 7, 11, 13, … 直到 `sqrt(n)`。
- `primes_up_to(limit)`：用埃拉托斯特尼筛法列出所有不大于 `limit` 的素数。

## 运行方法

```bash
python3 day-03/prime.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
