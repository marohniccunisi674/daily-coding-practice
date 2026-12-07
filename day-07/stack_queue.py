"""Day 7: stack and queue.

用列表实现栈（后进先出），用 collections.deque 实现队列（先进先出）。
"""

from collections import deque


class Stack:
    """后进先出的栈。"""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


class Queue:
    """先进先出的队列。"""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    stack = Stack()
    assert stack.is_empty()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert len(stack) == 3
    assert stack.peek() == 3
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.peek() == 1
    assert stack.pop() == 1
    assert stack.is_empty()

    queue = Queue()
    assert queue.is_empty()
    queue.enqueue("a")
    queue.enqueue("b")
    queue.enqueue("c")
    assert len(queue) == 3
    assert queue.peek() == "a"
    assert queue.dequeue() == "a"
    assert queue.dequeue() == "b"
    assert queue.peek() == "c"
    assert queue.dequeue() == "c"
    assert queue.is_empty()

    print("All tests passed.")
    print("Stack pops 3, 2, 1; queue dequeues a, b, c.")
