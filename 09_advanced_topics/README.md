# Advanced Topics

These topics are useful later. They are not first priority for intern interviews.

## 1. Fenwick Tree

Fenwick tree is also called Binary Indexed Tree.

Use for:

- dynamic prefix sum
- point update
- range query

Time:

- update: `O(log n)`
- prefix query: `O(log n)`

## 2. Segment Tree

Segment tree stores answers for ranges.

Use for:

- range min/max/sum query
- range update with lazy propagation (lan truyền lười)
- dynamic intervals

Time:

- build: `O(n)`
- query: `O(log n)`
- update: `O(log n)`

## 3. Advanced String

| Algorithm | Use |
| --- | --- |
| KMP | find one pattern in text |
| Z Algorithm | pattern matching |
| Rabin-Karp | rolling hash |
| Manacher | longest palindrome fast |
| Aho-Corasick | find many patterns |
| Suffix Array | advanced substring query |

For intern interviews, Trie and basic KMP idea are usually enough.

## 4. Advanced Graph

| Algorithm | Use |
| --- | --- |
| Tarjan SCC | strongly connected components |
| Kosaraju SCC | strongly connected components |
| Bridge finding | find critical edges |
| Articulation points | find critical vertices |
| Max Flow | maximum flow in network |
| Heavy-Light Decomposition | path query on tree |

## 5. When To Study

Study these after:

- arrays, strings, hash maps
- tree and graph traversal
- binary search
- heap
- basic DP
- greedy
- Union-Find

