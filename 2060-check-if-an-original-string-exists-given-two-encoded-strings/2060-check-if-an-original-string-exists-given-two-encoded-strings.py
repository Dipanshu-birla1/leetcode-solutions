class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def tok(s):
            res, i, n = [], 0, len(s)
            while i < n:
                if not s[i].isdigit():
                    res.append((0, ord(s[i])))
                    i += 1
                else:
                    j = i + 1
                    while j < n and s[j].isdigit():
                        j += 1
                    d = s[i:j]
                    k = len(d)
                    sums = [set() for _ in range(k + 1)]
                    sums[0].add(0)
                    for a in range(k):
                        v = 0
                        for b in range(a, k):
                            v = v * 10 + int(d[b])
                            for prev in sums[a]:
                                sums[b + 1].add(prev + v)
                    res.append((1, tuple(sorted(sums[-1]))))
                    i = j
            return res

        def span(ts):
            lo = hi = 0
            for k, v in ts:
                lo += v[0] if k else 1
                hi += v[-1] if k else 1
            return lo, hi

        a, b = tok(s1), tok(s2)
        na, nb = len(a), len(b)
        (la, ha), (lb, hb) = span(a), span(b)
        if la > hb or ha < lb:
            return False

        z = 1 << (max(ha, hb) + 1)
        neg, nonpos = z - 1, (z << 1) - 1
        dp = [[0] * (nb + 1) for _ in range(na + 1)]
        dp[0][0] = z

        for i in range(na + 1):
            for j in range(nb + 1):
                x = dp[i][j]
                if not x:
                    continue
                if i < na:
                    k, v = a[i]
                    if k:
                        for l in v:
                            dp[i + 1][j] |= x << l
                    else:
                        if x & neg:
                            dp[i + 1][j] |= (x & neg) << 1
                        if (x & z) and j < nb and not b[j][0] and v == b[j][1]:
                            dp[i + 1][j + 1] |= z
                if j < nb:
                    k, v = b[j]
                    if k:
                        for l in v:
                            dp[i][j + 1] |= x >> l
                    elif x & ~nonpos:
                        dp[i][j + 1] |= (x & ~nonpos) >> 1

        return bool(dp[na][nb] & z)