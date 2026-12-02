class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        p = list(range(len(s)))

        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        for a, b in pairs:
            x, y = find(a), find(b)
            if x != y:
                p[x] = y

        groups = {}
        for i, ch in enumerate(s):
            groups.setdefault(find(i), []).append(ch)

        for v in groups.values():
            v.sort(reverse=True)

        ans = [groups[find(i)].pop() for i in range(len(s))]
        return ''.join(ans)