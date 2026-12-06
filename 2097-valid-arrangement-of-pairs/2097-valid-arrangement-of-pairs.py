class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            adj[v].append(u)
            deg[v] += 1
            deg[u] -= 1
        for v, d in deg.items():
            if d == 1:
                break
        ans = []
        stack = [v]
        prev = None
        while stack:
            v = stack[-1]
            us = adj[v]
            if us:
                stack.append(us.pop())
            elif prev is None:
                prev = stack.pop()
            else:
                ans.append((prev, prev := stack.pop()))
        return ans