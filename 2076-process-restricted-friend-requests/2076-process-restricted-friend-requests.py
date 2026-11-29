class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        p = list(range(n))
        ans = []

        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        for u, v in requests:
            a, b = find(u), find(v)

            if a == b:
                ans.append(True)
                continue

            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (rx == a and ry == b) or (rx == b and ry == a):
                    ans.append(False)
                    break
            else:
                p[a] = b
                ans.append(True)

        return ans