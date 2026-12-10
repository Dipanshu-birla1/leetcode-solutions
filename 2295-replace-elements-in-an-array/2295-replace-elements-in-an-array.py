class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x: i for i, x in enumerate(nums)}

        for a, b in operations:
            i = pos.pop(a)
            pos[b] = i

        ans = [0] * len(nums)
        for x, i in pos.items():
            ans[i] = x

        return ans