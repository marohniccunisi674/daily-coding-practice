"""Day 10: binary tree.

用二叉搜索树实现插入、查找和三种深度优先遍历。
树的每个节点最多有两个孩子：左子树的值都比它小，
右子树的值都比它大，所以查找可以每次排除一半。
"""

from __future__ import annotations


class TreeNode:
    """二叉树节点：存一个值，并指向左右孩子。"""

    def __init__(
        self,
        value: int,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


class BinarySearchTree:
    """二叉搜索树：插入、查找、遍历、求高度。"""

    def __init__(self) -> None:
        self.root: TreeNode | None = None

    def insert(self, value: int) -> None:
        """插入一个值；已存在的值不重复插入。"""
        if self.root is None:
            self.root = TreeNode(value)
            return
        node = self.root
        while True:
            if value == node.value:
                return
            if value < node.value:
                if node.left is None:
                    node.left = TreeNode(value)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = TreeNode(value)
                    return
                node = node.right

    def find(self, value: int) -> TreeNode | None:
        """查找值等于 value 的节点，没找到返回 None。"""
        node = self.root
        while node is not None:
            if value == node.value:
                return node
            node = node.left if value < node.value else node.right
        return None

    def inorder(self) -> list[int]:
        """中序遍历：左、根、右；二叉搜索树的中序结果是排好序的。"""
        result: list[int] = []

        def visit(node: TreeNode | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

    def preorder(self) -> list[int]:
        """前序遍历：根、左、右。"""
        result: list[int] = []

        def visit(node: TreeNode | None) -> None:
            if node is None:
                return
            result.append(node.value)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    def postorder(self) -> list[int]:
        """后序遍历：左、右、根。"""
        result: list[int] = []

        def visit(node: TreeNode | None) -> None:
            if node is None:
                return
            visit(node.left)
            visit(node.right)
            result.append(node.value)

        visit(self.root)
        return result

    def height(self) -> int:
        """树的高度：空树为 0，只有一个节点为 1。"""

        def depth(node: TreeNode | None) -> int:
            if node is None:
                return 0
            return 1 + max(depth(node.left), depth(node.right))

        return depth(self.root)


if __name__ == "__main__":
    bst = BinarySearchTree()
    assert bst.inorder() == []
    assert bst.preorder() == []
    assert bst.postorder() == []
    assert bst.height() == 0
    assert bst.find(5) is None

    for value in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(value)
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]
    assert bst.preorder() == [5, 3, 2, 4, 7, 6, 8]
    assert bst.postorder() == [2, 4, 3, 6, 8, 7, 5]
    assert bst.height() == 3

    assert bst.find(4) is not None
    assert bst.find(4).value == 4
    assert bst.find(99) is None

    bst.insert(5)  # 重复值不插入
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]
    assert bst.height() == 3

    bst.insert(1)  # 加深左子树
    assert bst.inorder() == [1, 2, 3, 4, 5, 6, 7, 8]
    assert bst.height() == 4

    print("All tests passed.")
    print("inorder:", bst.inorder())
    print("preorder:", bst.preorder())
    print("height:", bst.height())
