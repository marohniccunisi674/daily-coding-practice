# Day 19：双指针

## 做法

- `two_sum_sorted(nums, target)`：数组已排序时，左右指针从两端向中间走。两数和太小只能右移左指针增大它，太大只能左移右指针减小它，每步永久排除一个元素，整体 O(n)、额外空间 O(1)。
- `remove_duplicates(nums)`：排序数组原地去重。慢指针标记下一个不同元素该放的位置，快指针向前扫描，遇到新值就写入慢指针处。返回新长度，前 k 个元素即去重结果。O(n)。

## 运行方法

```bash
python3 day-19/two_pointers.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
