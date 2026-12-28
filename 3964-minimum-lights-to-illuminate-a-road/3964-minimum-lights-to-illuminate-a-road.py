class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Mark coverage from existing working bulbs using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        # 2. Greedily add bulbs of radius 1 to cover remaining gaps
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            # Best placement is i + 1 (clamped to n - 1), covering up to i + 2
            ans += 1
            i += 3

        return ans