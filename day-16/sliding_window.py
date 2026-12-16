"""Day 16: sliding window.

用滑动窗口在一次扫描里解决子数组 / 子串问题：
右指针不断扩大窗口，窗口不满足条件时左指针收缩，
每个元素最多进出窗口一次，所以是线性时间。
"""

from __future__ import annotations


def max_window_sum(values: list[int], k: int) -> int | None:
    """长度恰好为 k 的子数组的最大和；k 不合法返回 None。"""
    if k < 1 or k > len(values):
        return None
    window = sum(values[:k])
    best = window
    for i in range(k, len(values)):
        window += values[i] - values[i - k]
        best = max(best, window)
    return best


def longest_unique_substring(text: str) -> int:
    """没有重复字符的最长子串长度。"""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def min_window_length(values: list[int], target: int) -> int | None:
    """和至少为 target 的最短子数组长度（元素均为正数）；不存在返回 None。"""
    left = 0
    window = 0
    best: int | None = None
    for right, value in enumerate(values):
        window += value
        while window >= target:
            length = right - left + 1
            best = length if best is None else min(best, length)
            window -= values[left]
            left += 1
    return best


if __name__ == "__main__":
    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_window_sum([2, 3, 4, 1, 5], 2) == 7
    assert max_window_sum([1, 2], 3) is None
    assert max_window_sum([1, 2], 0) is None
    assert max_window_sum([], 1) is None

    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0

    assert min_window_length([2, 3, 1, 2, 4, 3], 7) == 2
    assert min_window_length([1, 4, 4], 4) == 1
    assert min_window_length([1, 1, 1], 10) is None

    print("All tests passed.")
    print("max_window_sum:", max_window_sum([2, 1, 5, 1, 3, 2], 3))
    print("longest_unique_substring:", longest_unique_substring("abcabcbb"))
    print("min_window_length:", min_window_length([2, 3, 1, 2, 4, 3], 7))
