class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)

        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        dp = [0] + [float('inf')] * n
        total = c[n]

        for r in range(1, n + 1):
            x = p[r]
            for l in range(r):
                v = dp[l] + x * (c[r] - c[l])
                if l:
                    v += k * (total - c[l])
                dp[r] = min(dp[r], v)

        return dp[n] + k * total