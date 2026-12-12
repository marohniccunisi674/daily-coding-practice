# Day 12：图的广度优先搜索（BFS）

## 做法

- 图用邻接表表示：字典的键是节点，值是它相邻节点的列表。
- `bfs_order(graph, start)`：用队列（`collections.deque`）逐层遍历。节点入队时就标记为已访问，避免重复入队；出队顺序就是 BFS 访问顺序。
- `shortest_path(graph, start, goal)`：遍历时记录每个节点的父节点，第一次到达目标时沿父指针回溯，就得到边数最少的一条路径；不可达时返回 `None`。
- `distances(graph, start)`：记录每个可达节点距起点的边数，邻居的距离是当前节点距离加一。
- 起点或终点不在图中时分别返回空列表 / `None` / 空字典，孤立节点只访问自身。

BFS 适合无权图的最短路径，因为它按距离从小到大逐层扩散，第一次碰到目标时走过的边数一定最少。时间复杂度为 O(V + E)。

## 运行方法

```bash
python3 day-12/graph_bfs.py
```

脚本内置 `assert` 自测，运行成功会输出 `All tests passed.`，随后打印示例结果。
