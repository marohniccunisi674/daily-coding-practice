"""Day 18: prefix sum.

Build a prefix-sum array once so any range-sum query is O(1).
Also count subarrays whose sum equals a target, using prefix sums
seen so far in a hash map.
"""

from collections import Counter


def build_prefix(nums):
    """Return prefix where prefix[i] is the sum of nums[:i]."""
    prefix = [0]
    for value in nums:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """Sum of nums[left:right + 1] (inclusive) from a prefix array."""
    if left < 0 or right >= len(prefix) - 1 or left > right:
        raise ValueError("invalid range")
    return prefix[right + 1] - prefix[left]


def count_subarrays_with_sum(nums, target):
    """Count contiguous subarrays whose sum equals target."""
    seen = Counter({0: 1})
    running = 0
    count = 0
    for value in nums:
        running += value
        count += seen[running - target]
        seen[running] += 1
    return count


def main():
    nums = [2, -1, 3, 4, -2, 1]
    prefix = build_prefix(nums)

    assert prefix == [0, 2, 1, 4, 8, 6, 7]
    assert range_sum(prefix, 0, 5) == 7
    assert range_sum(prefix, 1, 3) == 6
    assert range_sum(prefix, 4, 4) == -2

    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3
    assert count_subarrays_with_sum([], 0) == 0
    assert count_subarrays_with_sum(nums, 7) == 2

    print("All tests passed.")
    print(f"nums = {nums}")
    print(f"prefix = {prefix}")
    print(f"range_sum(1, 3) = {range_sum(prefix, 1, 3)}")
    print(f"subarrays summing to 7: {count_subarrays_with_sum(nums, 7)}")


if __name__ == "__main__":
    main()
