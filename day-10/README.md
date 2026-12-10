# Day 10：二叉树

## 做法

- `TreeNode`：二叉树节点，存一个值，并指向左右孩子。
- `BinarySearchTree.insert(value)`：按二叉搜索树的规则插入（小了往左、大了往右），已存在的值不重复插入。
- `BinarySearchTree.find(value)`：从根出发，每次比较排除一半，没找到返回 `None`。
- `BinarySearchTree.inorder()`：中序遍历（左、根、右），二叉搜索树的中序结果是排好序的。
- `BinarySearchTree.preorder()`：前序遍历（根、左、右）。
- `BinarySearchTree.postorder()`：后序遍历（左、右、根）。
- `BinarySearchTree.height()`：树的高度，空树为 0，只有一个节点为 1。

## 运行方法

```bash
python3 day-10/binary_tree.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
