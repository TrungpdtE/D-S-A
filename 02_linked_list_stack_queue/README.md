# Linked List, Stack, Queue, Deque

## 1. Linked List

A linked list stores nodes. Each node points to the next node.

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

Important ideas:

| Idea | Meaning |
| --- | --- |
| dummy node | fake start node, easier delete/merge |
| fast and slow | two pointers moving at different speeds |
| reverse pointers | change `next` direction |

Common problems:

| Problem | Pattern |
| --- | --- |
| Reverse Linked List | pointer reversal |
| Merge Two Sorted Lists | two pointers |
| Linked List Cycle | fast and slow |
| Remove Nth Node From End | fast and slow |
| Reorder List | split, reverse, merge |
| Palindrome Linked List | reverse second half |

## 2. Stack

Stack uses LIFO: last in, first out (vào sau ra trước).

Use stack when:

- parentheses must match
- need last open item
- need undo-like behavior
- need monotonic stack
- parse expression

Common problems:

- Valid Parentheses
- Min Stack
- Daily Temperatures
- Next Greater Element
- Largest Rectangle in Histogram
- Decode String

## 3. Queue

Queue uses FIFO: first in, first out (vào trước ra trước).

Use queue for BFS and simulation.

Common problems:

- Binary Tree Level Order Traversal
- Number of Islands
- Rotting Oranges
- Moving Average from Data Stream
- Task Scheduler

## 4. Deque

Deque means double-ended queue (hàng đợi hai đầu).

Use `collections.deque`.

Common uses:

- BFS
- sliding window maximum
- 0-1 BFS
- palindrome check

