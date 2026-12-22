class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = defaultdict(int)
        for c in s:
            d[c] += 1
        
        return sum(sorted(d.values(), reverse=True)[k:])
