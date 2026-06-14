# Dynamic Programming

Dynamic programming, or DP, solves repeated subproblems by saving answers.

Use DP when:

1. The problem asks for optimal value, count ways, or possible/impossible.
2. The same subproblem appears many times.
3. Current answer can be built from smaller answers.

## 1. Two Styles

Top-down:

```text
recursion + memoization
```

Bottom-up:

```text
table from small cases to large cases
```

## 2. DP Thinking Steps

1. Define state (trạng thái).
2. Define transition (công thức chuyển).
3. Define base case (điều kiện dừng).
4. Choose answer location.
5. Check time and space.

## 3. Classic Examples

### Climbing Stairs

State:

```text
dp[i] = number of ways to reach step i
```

Transition:

```text
dp[i] = dp[i - 1] + dp[i - 2]
```

### House Robber

State:

```text
dp[i] = max money from first i houses
```

Transition:

```text
dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])
```

### 0/1 Knapsack

State:

```text
dp[i][w] = best value using first i items with capacity w
```

Transition:

```text
skip item: dp[i - 1][w]
take item: dp[i - 1][w - weight] + value
```

## 4. DP Families

| Family | Examples |
| --- | --- |
| 1D DP | Climbing Stairs, House Robber |
| Grid DP | Unique Paths, Minimum Path Sum |
| Knapsack | Coin Change, Partition Equal Subset Sum |
| Subsequence DP | LIS, LCS |
| String DP | Edit Distance, Regex Matching |
| Interval DP | Burst Balloons |
| Tree DP | House Robber III |
| Bitmask DP | Traveling Salesman |

## 5. Priority For Intern

Study these first:

1. Climbing Stairs
2. House Robber
3. Coin Change
4. Longest Increasing Subsequence
5. Longest Common Subsequence
6. Unique Paths
7. Word Break
8. Partition Equal Subset Sum

