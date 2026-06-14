"""Linked list, stack, queue, and deque demos."""

from collections import deque


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = ListNode()
    cur = dummy
    for value in values:
        cur.next = ListNode(value)
        cur = cur.next
    return dummy.next


def to_list(head):
    ans = []
    while head:
        ans.append(head.val)
        head = head.next
    return ans


def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def merge_two_lists(a, b):
    dummy = ListNode()
    cur = dummy

    while a and b:
        if a.val <= b.val:
            cur.next = a
            a = a.next
        else:
            cur.next = b
            b = b.next
        cur = cur.next

    cur.next = a or b
    return dummy.next


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def valid_parentheses(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def daily_temperatures(temperatures):
    ans = [0] * len(temperatures)
    stack = []

    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev = stack.pop()
            ans[prev] = i - prev
        stack.append(i)

    return ans


def sliding_window_max(nums, k):
    q = deque()
    ans = []

    for i, x in enumerate(nums):
        while q and q[0] <= i - k:
            q.popleft()
        while q and nums[q[-1]] <= x:
            q.pop()
        q.append(i)
        if i >= k - 1:
            ans.append(nums[q[0]])

    return ans


if __name__ == "__main__":
    head = build_list([1, 2, 3, 4])
    print("reverse_list:", to_list(reverse_list(head)))

    a = build_list([1, 2, 4])
    b = build_list([1, 3, 4])
    print("merge_two_lists:", to_list(merge_two_lists(a, b)))

    print("has_cycle:", has_cycle(build_list([1, 2, 3])))
    print("valid_parentheses:", valid_parentheses("({[]})"))
    print("daily_temperatures:", daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
    print("sliding_window_max:", sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))

