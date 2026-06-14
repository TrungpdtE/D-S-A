# Graphs

Graph has vertices (đỉnh) and edges (cạnh).

## 1. Graph Representation

Adjacency list:

```python
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1],
}
```

| Representation | Best for |
| --- | --- |
| adjacency list | most graph problems |
| adjacency matrix | small dense graph |
| edge list | Kruskal, Bellman-Ford |

## 2. DFS

DFS means depth-first search (tìm kiếm theo chiều sâu).

Use DFS for:

- connected components
- cycle detection
- tree path
- grid islands
- backtracking-like search

## 3. BFS

BFS means breadth-first search (tìm kiếm theo chiều rộng).

Use BFS for:

- shortest path in unweighted graph
- level-order traversal
- multi-source spread problem
- grid distance

## 4. Union-Find / DSU

Union-Find manages disjoint sets (tập rời nhau).

Core operations:

- `find(x)`: find group leader
- `union(a, b)`: merge groups

Optimizations:

- path compression (nén đường đi)
- union by size/rank (gộp theo kích thước/hạng)

Use for:

- connected components
- detect cycle in undirected graph
- redundant connection
- accounts merge
- Kruskal MST

## 5. Topological Sort

Topological sort orders tasks with dependencies (phụ thuộc).

Use for:

- course schedule
- build order
- prerequisite problems
- DAG processing

## 6. Shortest Path

| Algorithm | Use when |
| --- | --- |
| BFS | unweighted graph |
| Dijkstra | positive weights |
| Bellman-Ford | negative weights possible |
| Floyd-Warshall | all-pairs shortest path, small graph |

## 7. MST

MST means minimum spanning tree (cây khung nhỏ nhất).

Use when connecting all nodes with minimum total cost.

Algorithms:

- Kruskal: sort edges + Union-Find
- Prim: grow from node + heap

