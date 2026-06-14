# Core DSA Patterns

## 1. Brute Force

Try all possibilities. Good first step for understanding.

Common time:

- all pairs: `O(n^2)`
- all subsets: `O(2^n)`
- all permutations: `O(n!)`

## 2. Two Pointers

Use two indexes that move through data.

Signals:

- sorted array
- palindrome
- pair sum
- move/compact array
- merge sorted arrays

## 3. Sliding Window

Use for contiguous subarray/substring (liên tiếp).

Fixed-size window:

```text
window length is fixed, like exactly k items
```

Variable-size window:

```text
expand right, shrink left until condition is valid
```

## 4. Prefix Sum

Formula:

```text
prefix[0] = 0
prefix[i + 1] = prefix[i] + nums[i]
sum(l, r) = prefix[r + 1] - prefix[l]
```

Use for:

- range sum query
- subarray sum equals k
- pivot index
- 2D range sum

## 5. Difference Array

Use for many range updates.

For update `[l, r] += x`:

```text
diff[l] += x
diff[r + 1] -= x
```

Then prefix the diff array to get final values.

## 6. Backtracking

Backtracking means choose, explore, undo.

Template:

```python
def backtrack(path):
    if done:
        result.append(path[:])
        return

    for choice in choices:
        path.append(choice)
        backtrack(path)
        path.pop()
```

Use for:

- subsets
- permutations
- combinations
- N-Queens
- Sudoku
- word search

## 7. Greedy

Greedy chooses the best local action now.

It works only when local best leads to global best (tối ưu toàn cục).

Signals:

- intervals sorted by end time
- choose farthest reach
- choose smallest/largest with heap
- simple local rule can be proven

## 8. Monotonic Stack / Queue

Monotonic means always increasing or decreasing (đơn điệu).

Use monotonic stack for:

- next greater element
- previous smaller element
- daily temperatures
- largest rectangle in histogram

Use monotonic deque for:

- sliding window maximum

