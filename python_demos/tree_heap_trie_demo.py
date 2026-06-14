"""Tree, heap, and trie demos."""

from collections import deque
import heapq


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def invert_tree(root):
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def level_order(root):
    if not root:
        return []

    q = deque([root])
    ans = []

    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        ans.append(level)

    return ans


def is_valid_bst(root):
    def dfs(node, low, high):
        if not node:
            return True
        if not low < node.val < high:
            return False
        return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

    return dfs(root, float("-inf"), float("inf"))


def kth_smallest(root, k):
    stack = []
    cur = root

    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right

    raise ValueError("k is larger than tree size")


def merge_k_sorted_lists(lists):
    heap = []
    for list_index, values in enumerate(lists):
        if values:
            heapq.heappush(heap, (values[0], list_index, 0))

    ans = []
    while heap:
        value, list_index, item_index = heapq.heappop(heap)
        ans.append(value)
        next_index = item_index + 1
        if next_index < len(lists[list_index]):
            next_value = lists[list_index][next_index]
            heapq.heappush(heap, (next_value, list_index, next_index))

    return ans


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_word = True

    def search(self, word):
        node = self._find_node(word)
        return bool(node and node.is_word)

    def starts_with(self, prefix):
        return self._find_node(prefix) is not None

    def _find_node(self, text):
        node = self.root
        for ch in text:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node


if __name__ == "__main__":
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7))
    print("max_depth:", max_depth(root))
    print("level_order:", level_order(root))
    print("is_valid_bst:", is_valid_bst(root))
    print("kth_smallest:", kth_smallest(root, 3))
    print("merge_k_sorted_lists:", merge_k_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]))

    trie = Trie()
    trie.insert("apple")
    print("trie search apple:", trie.search("apple"))
    print("trie starts_with app:", trie.starts_with("app"))

