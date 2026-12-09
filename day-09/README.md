# Day 9：链表

## 做法

- `Node`：链表节点，存一个值，并指向下一个节点。
- `LinkedList.append(value)`：把值加到链表末尾；空链表时直接成为头节点。
- `LinkedList.prepend(value)`：把值加到链表开头。
- `LinkedList.find(value)`：从头遍历，找到第一个等于该值的节点，没找到返回 `None`。
- `LinkedList.delete(value)`：删除第一个等于该值的节点（头节点、中间节点、尾节点三种情况都处理），删掉返回 `True`，没找到返回 `False`。
- `LinkedList.reverse()`：原地反转链表，每次只改一个节点的指向。
- `LinkedList.to_list()`：把链表转成普通列表，方便检查。

## 运行方法

```bash
python3 day-09/linked_list.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
