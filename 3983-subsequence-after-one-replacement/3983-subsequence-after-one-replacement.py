class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        left = [-1] * n
        right = [m] * n

        j = 0
        for i, c in enumerate(s):
            while j < m and t[j] != c:
                j += 1
            if j == m:
                break
            left[i] = j
            j += 1

        if left[-1] != -1:
            return True

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        for i in range(n):
            if i and left[i - 1] == -1:
                continue
            if i < n - 1 and right[i + 1] == m:
                continue

            l = left[i - 1] if i else -1
            r = right[i + 1] if i < n - 1 else m

            if r - l > 1:
                return True

        return False