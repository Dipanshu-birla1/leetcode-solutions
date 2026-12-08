class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        best = float('inf')
        ans = 0
        n = len(nums)

        for i, x in enumerate(nums):
            left += x
            right = total - left

            diff = abs(left // (i + 1) - (right // (n - i - 1) if i < n - 1 else 0))

            if diff < best:
                best = diff
                ans = i

        return ans