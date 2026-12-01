
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc
                    + x // abc)

        l, r = 1, min(a, b, c) * n

        while l < r:
            m = (l + r) // 2
            if count(m) >= n:
                r = m
            else:
                l = m + 1

        return l