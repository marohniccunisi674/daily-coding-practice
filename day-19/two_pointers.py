"""Day 19: two pointers.

On a sorted array, move a left and a right pointer toward each other.
If the pair sum is too small, only moving left up can increase it;
if too large, only moving right down can decrease it. Each step
discards one element for good, so the scan is O(n) with O(1) space.
"""


def two_sum_sorted(nums, target):
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target.

    nums must be sorted ascending. Return None if no such pair exists.
    """
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates(nums):
    """Compact a sorted list in place, return the new length.

    The first k elements afterwards are the distinct values in order.
    A slow pointer marks where the next distinct value goes while a
    fast pointer scans ahead.
    """
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


def main():
    nums = [1, 2, 4, 7, 11, 15]

    assert two_sum_sorted(nums, 9) == (1, 3)
    assert two_sum_sorted(nums, 26) == (4, 5)
    assert two_sum_sorted(nums, 100) is None
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([5], 10) is None

    dup = [1, 1, 2, 2, 2, 3, 4, 4]
    k = remove_duplicates(dup)
    assert k == 4
    assert dup[:k] == [1, 2, 3, 4]
    assert remove_duplicates([]) == 0
    assert remove_duplicates([7, 7, 7]) == 1

    print("All tests passed.")
    print(f"nums = {nums}")
    print(f"two_sum_sorted(nums, 9) = {two_sum_sorted(nums, 9)}")
    print(f"deduped = {dup[:k]}")


if __name__ == "__main__":
    main()
