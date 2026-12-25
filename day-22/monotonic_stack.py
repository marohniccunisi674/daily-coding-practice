"""Day 22: Monotonic stack.

Two classic uses:
- next greater element for each position
- daily temperatures: days to wait for a warmer day
Both run in O(n) because each index is pushed and popped at most once.
"""


def next_greater_element(nums: list[int]) -> list[int]:
    """Return the next strictly greater value to the right, or -1."""
    result = [-1] * len(nums)
    stack: list[int] = []  # indices with decreasing values
    for i, value in enumerate(nums):
        while stack and nums[stack[-1]] < value:
            result[stack.pop()] = value
        stack.append(i)
    return result


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Return days to wait for a warmer temperature, or 0 if none."""
    result = [0] * len(temperatures)
    stack: list[int] = []  # indices with decreasing temperatures
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev = stack.pop()
            result[prev] = i - prev
        stack.append(i)
    return result


def _test() -> None:
    assert next_greater_element([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_element([]) == []
    assert next_greater_element([5, 4, 3]) == [-1, -1, -1]
    assert next_greater_element([1, 2, 3]) == [2, 3, -1]
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50]) == [1, 1, 0]
    assert daily_temperatures([50, 40, 30]) == [0, 0, 0]
    print("All tests passed.")
    print("next_greater_element([2, 1, 2, 4, 3]) =", next_greater_element([2, 1, 2, 4, 3]))
    print("daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) =",
          daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))


if __name__ == "__main__":
    _test()
