# Day 4：二分查找

## 做法

- `binary_search(arr, target)`：迭代版二分查找，返回目标值的下标，未找到返回 -1。每次取中间元素比较，排除一半区间，时间复杂度 O(log n)，要求输入已按升序排好。
- `binary_search_recursive(arr, target)`：递归版，逻辑相同，返回下标或 -1。
- `lower_bound(arr, target)`：返回第一个不小于目标值的元素下标；全部小于目标值时返回 `len(arr)`（可用于确定插入位置）。

## 运行方法

```bash
python3 day-04/binary_search.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
