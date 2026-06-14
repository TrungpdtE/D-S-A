"""Graph demos: DFS, BFS, Union-Find, topological sort, Dijkstra."""

from collections import defaultdict, deque
import heapq


def dfs_order(graph, start):
    seen = set()
    order = []

    def dfs(node):
        seen.add(node)
        order.append(node)
        for nei in graph[node]:
            if nei not in seen:
                dfs(nei)

    dfs(start)
    return order


def bfs_shortest_path(graph, start, target):
    q = deque([(start, 0)])
    seen = {start}

    while q:
        node, dist = q.popleft()
        if node == target:
            return dist
        for nei in graph[node]:
            if nei not in seen:
                seen.add(nei)
                q.append((nei, dist + 1))

    return -1


def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if (
            r < 0
            or r >= rows
            or c < 0
            or c >= cols
            or grid[r][c] == "0"
            or (r, c) in seen
        ):
            return
        seen.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                count += 1
                dfs(r, c)
    return count


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True


def find_redundant_connection(edges):
    uf = UnionFind(len(edges) + 1)
    for a, b in edges:
        if not uf.union(a, b):
            return [a, b]
    return []


def can_finish_courses(num_courses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * num_courses

    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1

    q = deque([i for i in range(num_courses) if indegree[i] == 0])
    taken = 0

    while q:
        node = q.popleft()
        taken += 1
        for nei in graph[node]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                q.append(nei)

    return taken == num_courses


def dijkstra(n, edges, start):
    graph = defaultdict(list)
    for a, b, weight in edges:
        graph[a].append((b, weight))

    dist = [float("inf")] * n
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        current_dist, node = heapq.heappop(heap)
        if current_dist > dist[node]:
            continue
        for nei, weight in graph[node]:
            new_dist = current_dist + weight
            if new_dist < dist[nei]:
                dist[nei] = new_dist
                heapq.heappush(heap, (new_dist, nei))

    return dist


if __name__ == "__main__":
    graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}
    print("dfs_order:", dfs_order(graph, 0))
    print("bfs_shortest_path:", bfs_shortest_path(graph, 0, 3))

    grid = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
    ]
    print("num_islands:", num_islands(grid))
    print("find_redundant_connection:", find_redundant_connection([[1, 2], [1, 3], [2, 3]]))
    print("can_finish_courses:", can_finish_courses(2, [[1, 0]]))
    print("dijkstra:", dijkstra(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1)], 0))

