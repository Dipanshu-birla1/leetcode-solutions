class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        ans = 0

        for i in range(n):
            if s[i] != 'H':
                continue

            if i > 0 and s[i - 1] == 'B':
                continue

            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
            else:
                return -1

            ans += 1

        return ans