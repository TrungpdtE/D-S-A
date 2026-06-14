"""Hashing, sorting, and binary search demos."""

from collections import Counter, defaultdict
import heapq


def contains_duplicate(nums):
    return len(nums) != len(set(nums))


def valid_anagram(a, b):
    return Counter(a) == Counter(b)


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = tuple(sorted(word))
        groups[key].append(word)
    return list(groups.values())


def subarray_sum_equals_k(nums, k):
    count_by_prefix = {0: 1}
    prefix = 0
    ans = 0

    for x in nums:
        prefix += x
        ans += count_by_prefix.get(prefix - k, 0)
        count_by_prefix[prefix] = count_by_prefix.get(prefix, 0) + 1

    return ans


def merge_intervals(intervals):
    intervals.sort(key=lambda item: item[0])
    merged = []

    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged


def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def lower_bound(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]


def top_k_frequent(nums, k):
    counts = Counter(nums)
    return [num for num, _ in counts.most_common(k)]


if __name__ == "__main__":
    print("contains_duplicate:", contains_duplicate([1, 2, 3, 1]))
    print("valid_anagram:", valid_anagram("anagram", "nagaram"))
    print("group_anagrams:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    print("subarray_sum_equals_k:", subarray_sum_equals_k([1, 1, 1], 2))
    print("merge_intervals:", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
    print("binary_search:", binary_search([1, 3, 5, 7], 5))
    print("lower_bound:", lower_bound([1, 3, 3, 5], 3))
    print("kth_largest:", kth_largest([3, 2, 1, 5, 6, 4], 2))
    print("top_k_frequent:", top_k_frequent([1, 1, 1, 2, 2, 3], 2))

