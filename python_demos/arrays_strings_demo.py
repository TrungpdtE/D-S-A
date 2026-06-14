"""Array, string, and matrix demos for DSA study."""


def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []


def max_profit(prices):
    best = 0
    min_price = float("inf")
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


def max_subarray(nums):
    best = nums[0]
    current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def product_except_self(nums):
    n = len(nums)
    ans = [1] * n

    prefix = 1
    for i in range(n):
        ans[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        ans[i] *= suffix
        suffix *= nums[i]

    return ans


def longest_unique_substring(s):
    seen = set()
    left = 0
    best = 0

    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)

    return best


def valid_palindrome(s):
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def spiral_order(matrix):
    if not matrix:
        return []

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    ans = []

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            ans.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            ans.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                ans.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                ans.append(matrix[row][left])
            left += 1

    return ans


if __name__ == "__main__":
    print("two_sum:", two_sum([2, 7, 11, 15], 9))
    print("max_profit:", max_profit([7, 1, 5, 3, 6, 4]))
    print("max_subarray:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print("product_except_self:", product_except_self([1, 2, 3, 4]))
    print("longest_unique_substring:", longest_unique_substring("abcabcbb"))
    print("valid_palindrome:", valid_palindrome("A man, a plan, a canal: Panama"))
    print("spiral_order:", spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))

