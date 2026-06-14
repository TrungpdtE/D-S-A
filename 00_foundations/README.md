# Foundations

## 1. Big O

Big O means algorithm complexity (độ phức tạp thuật toán). It describes how fast time or memory grows when input size grows.

Let `n` be input size.

| Big O | Simple meaning | Common example |
| --- | --- | --- |
| `O(1)` | constant (hằng số) | read `arr[i]` |
| `O(log n)` | cut search space many times | binary search |
| `O(n)` | scan once | find max in array |
| `O(n log n)` | sort-level speed | merge sort |
| `O(n^2)` | nested loops | compare all pairs |
| `O(2^n)` | all subsets | backtracking subsets |
| `O(n!)` | all permutations | full permutation search |

### Common Formulas

```text
1 + 2 + ... + n = n(n + 1) / 2
```

If a loop runs `1 + 2 + ... + n` times, time is `O(n^2)`.

```text
log2(n)
```

If the algorithm cuts the search space in half every step, time is often `O(log n)`.

```text
2^n
```

Number of subsets of `n` items.

```text
n!
```

Number of permutations (hoán vị) of `n` items.

## 2. Time And Space

Time complexity (độ phức tạp thời gian) measures operations.

Space complexity (độ phức tạp bộ nhớ) measures extra memory.

Example:

```python
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

- Time: `O(n)`
- Space: `O(n)`

## 3. Interview Rule

Start with a simple solution first. Then improve.

Example for Two Sum:

- Brute force (thử hết): `O(n^2)`
- HashMap: `O(n)`

## 4. Key Math Ideas

| Idea | Meaning | Useful for |
| --- | --- | --- |
| `a % b` | remainder (số dư) | cyclic index, hash, prefix modulo |
| GCD | greatest common divisor (ước chung lớn nhất) | math problems |
| LCM | least common multiple (bội chung nhỏ nhất) | scheduling, cycles |
| XOR | bit difference operation (phép toán bit khác nhau) | single number |
| Combination | choose items (tổ hợp) | counting, DP |

