class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a = sorted(nums)
        b = sorted(map(abs, nums), reverse=True)

        ans = 100000 * b[0] * b[1]

        if len(nums) >= 4:
            ans = max(ans, a[-1] * a[-2] * a[-3],
                      a[0] * a[1] * a[-1])

        return ans