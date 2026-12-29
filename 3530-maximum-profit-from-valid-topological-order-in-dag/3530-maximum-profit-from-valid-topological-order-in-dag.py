# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        order_by_score = sorted(range(n), key=lambda i: score[i])
        reorder = [0] * n
        for new_idx, old_idx in enumerate(order_by_score):
            reorder[old_idx] = new_idx
        sorted_score = [score[i] for i in order_by_score]

        above = [0] * n
        below = [0] * n
        above_list: List[List[int]] = [[] for _ in range(n)]
        below_list: List[List[int]] = [[] for _ in range(n)]
        in_deg = [0] * n

        for u, v in edges:
            a, b = reorder[u], reorder[v]
            above[b] |= 1 << a
            below[a] |= 1 << b
            above_list[b].append(a)
            below_list[a].append(b)
            in_deg[b] += 1

        topo: List[int] = []
        ready = [i for i, d in enumerate(in_deg) if d == 0]
        while ready:
            a = ready.pop()
            topo.append(a)
            for b in below_list[a]:
                above[b] |= above[a]
                in_deg[b] -= 1
                if in_deg[b] == 0:
                    ready.append(b)

        for b in reversed(topo):
            for a in above_list[b]:
                below[a] |= below[b]

        for a, b in combinations(range(n), 2):
            if above[a] == above[b] and below[a] == below[b]:
                above[b] |= 1 << a

        full_mask = (1 << n) - 1
        dp = {full_mask: 0}

        for rem_count in range(n, 0, -1):
            pos = n - rem_count + 1
            next_dp: dict[int, int] = {}

            for rem_mask, cur_profit in dp.items():
                if rem_mask.bit_count() != rem_count:
                    continue

                for i in range(n):
                    bit = 1 << i
                    if (rem_mask & bit) and (rem_mask & above[i]) == 0:
                        nxt_mask = rem_mask ^ bit
                        cand = cur_profit + sorted_score[i] * pos
                        if nxt_mask not in next_dp or cand > next_dp[nxt_mask]:
                            next_dp[nxt_mask] = cand

            dp = next_dp

        return dp.get(0, 0)