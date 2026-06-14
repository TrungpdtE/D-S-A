# Trees, Heaps, Tries

## 1. Binary Tree

A binary tree node has at most two children.

Traversal (duyệt):

| Traversal | Order |
| --- | --- |
| preorder | root, left, right |
| inorder | left, root, right |
| postorder | left, right, root |
| level-order | BFS by level |

Common problems:

| Problem | Pattern |
| --- | --- |
| Maximum Depth | DFS |
| Same Tree | DFS |
| Invert Binary Tree | DFS |
| Diameter of Binary Tree | bottom-up DFS |
| Balanced Binary Tree | height DFS |
| Level Order Traversal | BFS |
| Path Sum | DFS |
| Lowest Common Ancestor | DFS |

## 2. Binary Search Tree

BST property:

```text
left subtree values < root value < right subtree values
```

Inorder traversal of a BST gives sorted values.

Common problems:

- Validate BST
- Kth Smallest in BST
- Search in BST
- Insert into BST

## 3. Heap

Heap is a priority queue (hàng đợi ưu tiên).

Python `heapq` is a min heap.

| Operation | Time |
| --- | --- |
| push | `O(log n)` |
| pop | `O(log n)` |
| peek | `O(1)` |

Use heap for:

- top k
- kth largest
- merge k sorted lists
- meeting rooms
- median from data stream
- task scheduler

For max heap in Python, store negative values.

## 4. Trie

Trie is a prefix tree (cây tiền tố). It is useful for words and prefix search.

Operations:

| Operation | Time |
| --- | --- |
| insert word | `O(L)` |
| search word | `O(L)` |
| startsWith prefix | `O(L)` |

`L` is word length.

Common problems:

- Implement Trie
- Design Add and Search Words
- Word Search II
- Replace Words

