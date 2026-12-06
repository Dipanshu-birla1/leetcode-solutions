class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = Counter()

        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = pairs[0][0]
        for x, d in deg.items():
            if d == 1:
                start = x
                break

        st = [start]
        path = []

        while st:
            u = st[-1]
            if adj[u]:
                st.append(adj[u].pop())
            else:
                path.append(st.pop())

        path.reverse()
        return list(zip(path, path[1:]))