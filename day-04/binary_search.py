"""Day 4: 二分查找 (binary search)

在已排序的列表中查找目标值，并找出下界（第一个不小于目标值的下标）。

二分查找：每次取中间元素与目标比较，排除一半区间，
时间复杂度 O(log n)，要求输入列表已按升序排好。
"""

from __future__ import annotations


def binary_search(arr: list[int], target: int) -> int:
    """返回 target 在 arr 中的下标，未找到返回 -1（迭代版）。"""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_recursive(arr: list[int], target: int, lo: int = 0, hi: int | None = None) -> int:
    """返回 target 在 arr 中的下标，未找到返回 -1（递归版）。"""
    if hi is None:
        hi = len(arr) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, hi)
    return binary_search_recursive(arr, target, lo, mid - 1)


def lower_bound(arr: list[int], target: int) -> int:
    """返回第一个 >= target 的元素下标；全部小于 target 时返回 len(arr)。"""
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _self_test() -> None:
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    # 找到：开头、中间、结尾
    assert binary_search(arr, 2) == 0
    assert binary_search(arr, 16) == 4
    assert binary_search(arr, 91) == 9
    # 未找到：小于最小值、大于最大值、落在空隙
    assert binary_search(arr, 1) == -1
    assert binary_search(arr, 100) == -1
    assert binary_search(arr, 20) == -1
    # 空列表与单元素
    assert binary_search([], 5) == -1
    assert binary_search([7], 7) == 0
    assert binary_search([7], 3) == -1
    # 递归版与迭代版一致
    for target in [2, 5, 8, 12, 16, 23, 38, 56, 72, 91, 0, 20, 100]:
        assert binary_search_recursive(arr, target) == binary_search(arr, target)
    assert binary_search_recursive([], 5) == -1
    # 下界
    assert lower_bound(arr, 16) == 4
    assert lower_bound(arr, 17) == 5
    assert lower_bound(arr, 1) == 0
    assert lower_bound(arr, 100) == len(arr)
    assert lower_bound([], 5) == 0
    print("All tests passed.")


if __name__ == "__main__":
    _self_test()
    sample = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print("binary_search(sample, 23) =", binary_search(sample, 23))
    print("binary_search(sample, 20) =", binary_search(sample, 20))
    print("lower_bound(sample, 17) =", lower_bound(sample, 17))
