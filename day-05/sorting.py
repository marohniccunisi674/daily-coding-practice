"""Day 5: sorting (merge sort).

用归并排序对数字列表升序排序，并保留原列表不变。
归并排序：不断把列表分成两半分别排序，再把两个已排序的
一半合并成一个有序列表，时间复杂度 O(n log n)。
"""

def merge_sort(nums):
    """返回一个新的升序列表，不修改输入。"""
    if len(nums) <= 1:
        return list(nums)
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]
    assert merge_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    original = [3, 1, 2]
    assert merge_sort(original) == [1, 2, 3]
    assert original == [3, 1, 2]
    print("All tests passed.")
    print(merge_sort([5, 2, 9, 1, 5, 6]))
