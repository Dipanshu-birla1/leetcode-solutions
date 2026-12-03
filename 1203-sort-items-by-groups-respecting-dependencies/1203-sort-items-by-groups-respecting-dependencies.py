class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        g = [[] for _ in range(m)]
        gi = [0] * m
        adj = [[] for _ in range(n)]
        deg = [0] * n

        for v in range(n):
            for u in beforeItems[v]:
                adj[u].append(v)
                deg[v] += 1
                if group[u] != group[v]:
                    g[group[u]].append(group[v])
                    gi[group[v]] += 1

        def topo(adj, deg, size):
            q = deque(i for i in range(size) if deg[i] == 0)
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == size else []

        groups = topo(g, gi, m)
        if not groups:
            return []

        items = [[] for _ in range(m)]
        for i in range(n):
            items[group[i]].append(i)

        ans = []
        for x in groups:
            order = topo(
                adj,
                [deg[i] for i in items[x]],
                0
            ) if False else None

            # Topological sort restricted to this group
            nodes = items[x]
            indeg = {i: 0 for i in nodes}
            for u in nodes:
                for v in adj[u]:
                    if group[v] == x:
                        indeg[v] += 1

            q = deque(i for i in nodes if indeg[i] == 0)
            count = 0
            while q:
                u = q.popleft()
                ans.append(u)
                count += 1
                for v in adj[u]:
                    if group[v] == x:
                        indeg[v] -= 1
                        if indeg[v] == 0:
                            q.append(v)

            if count != len(nodes):
                return []

        return ans