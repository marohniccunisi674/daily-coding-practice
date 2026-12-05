# Day 5：排序

## 做法

- `merge_sort(nums)`：归并排序，返回一个新的升序列表，不修改输入。先把列表分成两半递归排序，再把两个有序的一半合并。
- 时间复杂度 O(n log n)，适合需要稳定排序的场景。

## 运行方法

```bash
python3 day-05/sorting.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印一个排序示例。
