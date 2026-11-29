class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        # Initialize the Union-Find
        fa = list(range(n))  # fa[i] = i
        size = [1] * n

        def find(x: int) -> int:
            if fa[x] != x:
                fa[x] = find(fa[x])
            return fa[x]

        # ban[i][x] indicates that the component with representative i
        # cannot be merged with the component with representative x
        ban = [set() for _ in range(n)]
        # Initialize the pairs of components that cannot be merged
        for x, y in restrictions:
            ban[x].add(y)
            ban[y].add(x)  # Bidirectional

        ans = [False] * len(requests)
        for i, (u, v) in enumerate(requests):
            # Merge the component with representative u
            # with the component with representative v
            u, v = find(u), find(v)
            if u == v:  # Already merged
                ans[i] = True
                continue
            if v in ban[u]:  # Cannot be merged
                continue

            # Union by size: always merge the smaller component into the larger one
            if size[u] > size[v]:
                u, v = v, u

            # After merging u into v, any component that cannot be merged with u
            # also cannot be merged with v
            for x in ban[u]:
                ban[v].add(x)
                ban[x].discard(u)  # Remove the old representative
                ban[x].add(v)  # Add the new representative

            fa[u] = v  # Merge the components in the Union-Find
            size[v] += size[u]
            ans[i] = True

        return ans