# Sorting And Searching

## 1. Sorting

Sorting puts items in order. Many interview solutions start with sorting.

| Algorithm | Time average | Space | Note |
| --- | --- | --- | --- |
| Bubble Sort | `O(n^2)` | `O(1)` | learn idea only |
| Selection Sort | `O(n^2)` | `O(1)` | learn idea only |
| Insertion Sort | `O(n^2)` | `O(1)` | good for almost sorted data |
| Merge Sort | `O(n log n)` | `O(n)` | stable (ổn định) |
| Quick Sort | `O(n log n)` average | `O(log n)` | fast in practice |
| Heap Sort | `O(n log n)` | `O(1)` | uses heap |
| Counting Sort | `O(n + k)` | `O(k)` | small value range |

Python sorting:

```python
nums.sort()
items.sort(key=lambda x: x[0])
```

## 2. Sorting Problem Signals

| Signal | Think about |
| --- | --- |
| intervals | sort by start or end |
| need smallest/largest order | sort or heap |
| pair/triplet sum | sort + two pointers |
| custom order | comparator or key |
| group close values | sort first |

## 3. Binary Search

Binary search works when the search space is sorted or monotonic (đơn điệu).

Template:

```python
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
```

Lower bound:

```text
first index where nums[i] >= target
```

Upper bound:

```text
first index where nums[i] > target
```

## 4. Binary Search On Answer

Use when asking minimum or maximum value that satisfies a condition.

Examples:

- Koko Eating Bananas
- Capacity to Ship Packages
- Minimum Days to Make Bouquets

Rule:

```text
If can(x) is True, and can(x + 1) is also True, then binary search can be used.
```

