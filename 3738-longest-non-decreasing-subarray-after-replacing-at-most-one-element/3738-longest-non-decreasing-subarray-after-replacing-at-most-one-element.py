class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        best = 2
        p = -(nums[0] <= nums[1])
        j = p + 1

        for i in range(2, n):
            if nums[i - 1] <= nums[i]:
                continue

            length = i - p
            if length > best:
                best = length

            if (nums[i - 2] <= nums[i] or
                    (i + 1 < n and nums[i - 1] <= nums[i + 1])):
                p = j
            else:
                p = i - 1

            j = i

        if p < 0:
            return n

        length = n - p
        return length if length > best else best