from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, d):
            if i == n and j == m:
                return d == 0

            if i < n and s1[i].isdigit():
                x = 0
                while i < n and s1[i].isdigit():
                    x = x * 10 + int(s1[i])
                    i += 1
                    if dfs(i, j, d + x):
                        return True
                return False

            if j < m and s2[j].isdigit():
                x = 0
                while j < m and s2[j].isdigit():
                    x = x * 10 + int(s2[j])
                    j += 1
                    if dfs(i, j, d - x):
                        return True
                return False

            if d > 0 and j < m:
                return dfs(i, j + 1, d - 1)

            if d < 0 and i < n:
                return dfs(i + 1, j, d + 1)

            if i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, d)

            return False

        return dfs(0, 0, 0)
        