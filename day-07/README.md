# Day 7：栈和队列

## 做法

- `Stack`：用列表实现后进先出（LIFO）的栈，提供 `push`、`pop`、`peek`、`is_empty`。
- `Queue`：用 `collections.deque` 实现先进先出（FIFO）的队列，提供 `enqueue`、`dequeue`、`peek`、`is_empty`。
- 空栈 `pop` / `peek`、空队列 `dequeue` / `peek` 时抛出 `IndexError`。

## 运行方法

```bash
python3 day-07/stack_queue.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
