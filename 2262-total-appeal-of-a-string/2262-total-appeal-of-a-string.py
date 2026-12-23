import numpy as np
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        idx = np.frombuffer(s.encode("ascii"), dtype=np.uint8) - 97

        prev = np.full(n, -1, dtype=np.int64)
        for c in range(26):
            occ = np.flatnonzero(idx == c)
            if occ.size > 1:
                prev[occ[1:]] = occ[:-1]

        right = np.arange(n, 0, -1, dtype=np.int64)
        return int((n - 1) * n * (n + 1) // 6 - np.dot(right, prev))