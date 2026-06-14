"""Core patterns and dynamic programming demos."""


def three_sum(nums):
    nums.sort()
    ans = []

    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                ans.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1

    return ans


def prefix_range_sum(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)

    def query(left, right):
        return prefix[right + 1] - prefix[left]

    return query


def difference_array_after_updates(n, updates):
    diff = [0] * (n + 1)
    for left, right, value in updates:
        diff[left] += value
        if right + 1 < len(diff):
            diff[right + 1] -= value

    ans = []
    running = 0
    for i in range(n):
        running += diff[i]
        ans.append(running)
    return ans


def subsets(nums):
    ans = []

    def backtrack(start, path):
        ans.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return ans


def coin_change(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for total in range(1, amount + 1):
        for coin in coins:
            if total >= coin:
                dp[total] = min(dp[total], dp[total - coin] + 1)

    return -1 if dp[amount] == amount + 1 else dp[amount]


def longest_increasing_subsequence(nums):
    if not nums:
        return 0

    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)


def word_break(s, words):
    word_set = set(words)
    dp = [False] * (len(s) + 1)
    dp[0] = True

    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[-1]


if __name__ == "__main__":
    print("three_sum:", three_sum([-1, 0, 1, 2, -1, -4]))

    range_sum = prefix_range_sum([1, 2, 3, 4, 5])
    print("prefix_range_sum query 1..3:", range_sum(1, 3))

    print("difference_array_after_updates:", difference_array_after_updates(5, [(1, 3, 2), (2, 4, 3)]))
    print("subsets:", subsets([1, 2, 3]))
    print("coin_change:", coin_change([1, 2, 5], 11))
    print("longest_increasing_subsequence:", longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))
    print("word_break:", word_break("leetcode", ["leet", "code"]))

