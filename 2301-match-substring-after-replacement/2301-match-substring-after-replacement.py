class Solution:
    def matchReplacement(self, s, sub, mappings):
        pos = {}
        for i, c in enumerate(s):
            pos[c] = pos.get(c, 0) | (1 << i)
        allow = {}
        for a, b in mappings:
            allow.setdefault(a, set()).add(b)
        cache = {}
        res = (1 << len(s)) - 1
        for j, c in enumerate(sub):
            if c not in cache:
                m = pos.get(c, 0)
                for b in allow.get(c, ()):
                    m |= pos.get(b, 0)
                cache[c] = m
            res &= cache[c] >> j
            if not res:
                return False
        return res != 0