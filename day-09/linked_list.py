"""Day 9: linked list.

用单向链表实现插入、查找、删除和反转。
链表的关键是：每个节点只知道下一个节点，
增删节点只需改一两个指针，不用移动其他元素。
"""

from __future__ import annotations


class Node:
    """链表节点：存一个值，并指向下一个节点。"""

    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
    """单向链表，头插、尾插、查找、删除、反转。"""

    def __init__(self) -> None:
        self.head: Node | None = None

    def append(self, value: int) -> None:
        """把值加到链表末尾。"""
        if self.head is None:
            self.head = Node(value)
            return
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(value)

    def prepend(self, value: int) -> None:
        """把值加到链表开头。"""
        self.head = Node(value, self.head)

    def find(self, value: int) -> Node | None:
        """找到第一个等于 value 的节点，没找到返回 None。"""
        node = self.head
        while node is not None:
            if node.value == value:
                return node
            node = node.next
        return None

    def delete(self, value: int) -> bool:
        """删除第一个等于 value 的节点；删掉返回 True，没找到返回 False。"""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        node = self.head
        while node.next is not None:
            if node.next.value == value:
                node.next = node.next.next
                return True
            node = node.next
        return False

    def reverse(self) -> None:
        """原地反转链表。"""
        prev: Node | None = None
        node = self.head
        while node is not None:
            nxt = node.next
            node.next = prev
            prev = node
            node = nxt
        self.head = prev

    def to_list(self) -> list[int]:
        """把链表转成普通列表，方便检查。"""
        result: list[int] = []
        node = self.head
        while node is not None:
            result.append(node.value)
            node = node.next
        return result


if __name__ == "__main__":
    ll = LinkedList()
    assert ll.to_list() == []
    assert ll.find(1) is None
    assert ll.delete(1) is False

    ll.append(1)
    ll.append(2)
    ll.append(3)
    assert ll.to_list() == [1, 2, 3]

    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3]

    assert ll.find(2) is not None
    assert ll.find(2).value == 2
    assert ll.find(99) is None

    assert ll.delete(0) is True  # 删头节点
    assert ll.to_list() == [1, 2, 3]
    assert ll.delete(2) is True  # 删中间节点
    assert ll.to_list() == [1, 3]
    assert ll.delete(3) is True  # 删尾节点
    assert ll.to_list() == [1]
    assert ll.delete(99) is False
    assert ll.to_list() == [1]

    ll.append(2)
    ll.append(3)
    ll.reverse()
    assert ll.to_list() == [3, 2, 1]
    ll.reverse()
    assert ll.to_list() == [1, 2, 3]

    print("All tests passed.")
    print("linked list:", ll.to_list())
    ll.reverse()
    print("reversed:", ll.to_list())
