class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        d = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if d[i] == d[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if d[i] == d[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 2)

        for i in range(1, n - 1):
            x = d[i - 1] + d[i]

            if x & 1:
                continue

            diff = x // 2
            l = left[i - 2] if i > 1 and d[i - 2] == diff else 0
            r = right[i + 1] if i < n - 2 and d[i + 1] == diff else 0

            ans = max(ans, l + r + 3)

        return ans