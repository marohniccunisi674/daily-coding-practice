"""Day 14: heap.

用数组实现一个最小堆：父节点的值不大于孩子，
堆顶就是最小值。用它做优先队列，每次取走当前最小的元素。
"""

from __future__ import annotations


class MinHeap:
    """最小堆：push、pop、peek，用数组存完全二叉树。"""

    def __init__(self) -> None:
        self._data: list[int] = []

    def __len__(self) -> int:
        """堆里元素的数量。"""
        return len(self._data)

    def peek(self) -> int | None:
        """看堆顶的最小值，不取走；空堆返回 None。"""
        return self._data[0] if self._data else None

    def push(self, value: int) -> None:
        """放入一个值，再向上冒泡到合适的位置。"""
        self._data.append(value)
        index = len(self._data) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self._data[parent] <= self._data[index]:
                break
            self._data[parent], self._data[index] = (
                self._data[index],
                self._data[parent],
            )
            index = parent

    def pop(self) -> int | None:
        """取走并返回最小值；空堆返回 None。"""
        if not self._data:
            return None
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sink(0)
        return smallest

    def _sink(self, index: int) -> None:
        """把 index 处的元素向下沉，和较小的孩子交换。"""
        size = len(self._data)
        while True:
            left = 2 * index + 1
            right = left + 1
            smallest = index
            if left < size and self._data[left] < self._data[smallest]:
                smallest = left
            if right < size and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == index:
                return
            self._data[index], self._data[smallest] = (
                self._data[smallest],
                self._data[index],
            )
            index = smallest


def heap_sort(values: list[int]) -> list[int]:
    """用最小堆排序：全部 push 进去，再依次 pop 出来。"""
    heap = MinHeap()
    for value in values:
        heap.push(value)
    return [heap.pop() for _ in range(len(values))]  # type: ignore[misc]


if __name__ == "__main__":
    heap = MinHeap()
    assert len(heap) == 0
    assert heap.peek() is None
    assert heap.pop() is None

    for value in [5, 3, 8, 1, 9, 2]:
        heap.push(value)
    assert len(heap) == 6
    assert heap.peek() == 1

    assert heap.pop() == 1
    assert heap.pop() == 2
    assert heap.peek() == 3
    assert len(heap) == 4

    heap.push(0)
    assert heap.peek() == 0
    assert [heap.pop() for _ in range(len(heap))] == [0, 3, 5, 8, 9]
    assert len(heap) == 0
    assert heap.pop() is None

    assert heap_sort([]) == []
    assert heap_sort([4, 1, 3, 1, 2]) == [1, 1, 2, 3, 4]
    assert heap_sort([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]

    print("All tests passed.")
    print("heap_sort:", heap_sort([5, 3, 8, 1, 9, 2]))
