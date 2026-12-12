class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')
        for n in nums:
            if n > max1:
                max1, max2 = n, max1
            elif n > max2:
                max2 = n
            if n < min1:
                min1, min2 = n, min1
            elif n < min2:
                min2 = n
        comparison = (abs(min1 * min2), abs(min1 * max1), abs(max1 * max2))
        return max(comparison) * pow(10, 5)