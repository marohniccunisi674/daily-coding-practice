"""Day 8: recursion.

用递归实现阶乘、斐波那契数列和列表求和。
递归的关键是：明确基准情形，再把问题缩小到更小的同类问题。
"""

from functools import lru_cache


def factorial(n: int) -> int:
    """返回 n!；n < 0 时抛出 ValueError。"""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    """返回第 n 个斐波那契数（fibonacci(0) = 0, fibonacci(1) = 1）。"""
    if n < 0:
        raise ValueError("fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(nums: list[int]) -> int:
    """递归求列表元素之和，空列表为 0。"""
    if not nums:
        return 0
    return nums[0] + recursive_sum(nums[1:])


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert recursive_sum([]) == 0
    assert recursive_sum([1, 2, 3, 4]) == 10
    assert recursive_sum([-1, 1, 5]) == 5
    print("All tests passed.")
    print("factorial(5) =", factorial(5))
    print("fibonacci(10) =", fibonacci(10))
    print("recursive_sum([1, 2, 3, 4]) =", recursive_sum([1, 2, 3, 4]))
