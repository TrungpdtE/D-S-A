# Arrays, Lists, Strings, Matrix

## 1. Array / List

An array stores items in order. Python `list` is the normal array-like structure.

Main operations:

| Operation | Time |
| --- | --- |
| access by index | `O(1)` |
| append at end | `O(1)` average |
| insert at middle | `O(n)` |
| delete at middle | `O(n)` |
| scan all items | `O(n)` |

## 2. Common Array Patterns

| Pattern | Signal in problem |
| --- | --- |
| scan once | max, min, sum, count |
| two pointers | sorted array, left/right, pair sum |
| sliding window | subarray (mảng con liên tiếp), longest, shortest |
| prefix sum | range sum, subarray sum |
| difference array | many range updates |
| binary search | sorted array, monotonic answer |
| sorting + greedy | intervals, choose best after sorting |

## 3. Important Array Problems

| Problem | Main idea |
| --- | --- |
| Two Sum | HashMap |
| Best Time to Buy and Sell Stock | keep minimum price |
| Maximum Subarray | Kadane algorithm |
| Product of Array Except Self | prefix and suffix |
| Move Zeroes | slow and fast pointers |
| 3Sum | sort + two pointers |
| Search in Rotated Sorted Array | binary search variant |
| Spiral Matrix | boundary traversal |

## 4. String

A string is like an array of characters.

Common string tasks:

| Task | Pattern |
| --- | --- |
| count characters | HashMap or fixed array |
| palindrome | two pointers |
| longest substring | sliding window |
| valid parentheses | stack |
| prefix search | trie |
| pattern matching | KMP or Rabin-Karp |

## 5. Matrix

A matrix is a 2D array.

Useful direction arrays:

```python
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
```

Common matrix problems:

- Number of Islands: DFS/BFS
- Rotting Oranges: multi-source BFS (BFS nhiều nguồn)
- Spiral Matrix: boundary traversal
- Set Matrix Zeroes: in-place marking
- Word Search: backtracking

## 6. Tricks

- For pair sum in unsorted array, use HashMap.
- For pair sum in sorted array, use two pointers.
- For repeated character window, use `set` or `dict`.
- For range sum queries, build prefix sum once.
- For many interval updates, use difference array.

