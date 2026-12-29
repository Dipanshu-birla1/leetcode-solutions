class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Fast path: no dependencies means sorting ascending is always optimal
        if not edges:
            score.sort()
            return sum((i + 1) * s for i, s in enumerate(score))

        # need[v] = bitmask of all prerequisites u for edge u -> v
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        full = 1 << n
        dp = [-1] * full
        dp[0] = 0

        for mask in range(full):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & need[i]) == need[i]:
                    nmask = mask | bit
                    val = cur + score[i] * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[full - 1]