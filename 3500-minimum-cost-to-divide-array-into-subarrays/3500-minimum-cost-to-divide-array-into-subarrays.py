class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        base = k * sum(cost)
        ms = [0]
        bs = [0]
        head = 0
        sn = sc = ans = 0

        for x, w in zip(nums, cost):
            sn += x
            sc += w

            # Advance head while the next line is better or equal at sn.
            nxt_idx = head + 1
            n_lines = len(ms)
            cur_val = ms[head] * sn + bs[head]
            while nxt_idx < n_lines:
                nxt_val = ms[nxt_idx] * sn + bs[nxt_idx]
                if nxt_val <= cur_val:
                    head = nxt_idx
                    nxt_idx += 1
                    cur_val = nxt_val
                else:
                    break

            ans = sn * sc + base + cur_val
            m = -sc
            b = ans - k * sc

            # Atleast 2 lines before popping.
            while len(ms) - head > 1:
                m1, b1 = ms[-1], bs[-1]
                if (b1 - bs[-2]) * (m1 - m) >= (b - b1) * (ms[-2] - m1):
                    ms.pop()
                    bs.pop()
                else:
                    break

            ms.append(m)
            bs.append(b)

        return ans