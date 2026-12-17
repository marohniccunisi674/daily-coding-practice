"""Day 17: greedy interval scheduling.

贪心选活动：按结束时间从早到晚排序，每次选下一个
与已选活动不冲突、且结束最早的活动。
这样给后面留的时间最多，选出的活动数是最优的。
"""

from __future__ import annotations


def max_activities(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """从 (start, end) 区间里选出最多互不重叠的区间。

    相接的区间（一个的 end 等于另一个的 start）不算冲突。
    输入顺序任意，返回按时间先后选中的区间。
    """
    chosen: list[tuple[int, int]] = []
    last_end: int | None = None
    for start, end in sorted(intervals, key=lambda item: (item[1], item[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_removals(intervals: list[tuple[int, int]]) -> int:
    """至少删掉几个区间，剩下的才互不重叠。"""
    return len(intervals) - len(max_activities(intervals))


if __name__ == "__main__":
    assert max_activities([]) == []
    assert max_activities([(1, 3)]) == [(1, 3)]

    # 经典例子：先结束的优先
    activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16)]
    assert max_activities(activities) == [(1, 4), (5, 7), (8, 11), (12, 16)]

    # 相接不算冲突
    assert max_activities([(1, 2), (2, 3), (3, 4)]) == [(1, 2), (2, 3), (3, 4)]

    # 输入乱序也能选对
    assert max_activities([(5, 7), (1, 4), (8, 11)]) == [(1, 4), (5, 7), (8, 11)]

    # 全部重叠时只选一个结束最早的
    assert max_activities([(1, 10), (2, 9), (3, 8)]) == [(3, 8)]

    assert min_removals([(1, 2), (2, 3), (3, 4)]) == 0
    assert min_removals([(1, 2), (1, 2), (1, 2)]) == 2
    assert min_removals([(1, 100), (11, 22), (1, 11), (2, 12)]) == 2

    print("All tests passed.")
    print("chosen:", max_activities(activities))
    print("min_removals:", min_removals(activities))
