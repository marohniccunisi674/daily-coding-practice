"""Fenwick tree (binary indexed tree): point update, prefix/range sum in O(log n)."""


class FenwickTree:
    def __init__(self, values):
        self.n = len(values)
        self.bit = [0] * (self.n + 1)
        for i, v in enumerate(values):
            self.add(i, v)

    def add(self, index, delta):
        if not 0 <= index < self.n:
            raise IndexError("index out of range")
        i = index + 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def prefix_sum(self, index):
        """Sum of values[0..index] inclusive; index=-1 gives 0."""
        if index < -1 or index >= self.n:
            raise IndexError("index out of range")
        total, i = 0, index + 1
        while i > 0:
            total += self.bit[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):
        if left > right:
            raise ValueError("left must not exceed right")
        return self.prefix_sum(right) - self.prefix_sum(left - 1)


if __name__ == "__main__":
    ft = FenwickTree([1, 3, 5, 7, 9])
    assert ft.prefix_sum(0) == 1
    assert ft.prefix_sum(4) == 25
    assert ft.range_sum(1, 3) == 15
    ft.add(2, 10)  # values become [1, 3, 15, 7, 9]
    assert ft.range_sum(0, 4) == 35
    assert ft.range_sum(2, 2) == 15
    assert FenwickTree([]).prefix_sum(-1) == 0
    for bad in (lambda: ft.add(5, 1), lambda: ft.range_sum(3, 1)):
        try:
            bad()
        except (IndexError, ValueError):
            pass
        else:
            raise AssertionError("expected an error")
    print("All tests passed.")
    print("range_sum(1, 3) =", ft.range_sum(1, 3))
