class Solution:
    def arrayChange(self, nums: list[int], ops: list[list[int]]) -> list[int]:
        final_map = {}
        get = final_map.get
        for old_val, new_val in reversed(ops):
            final_map[old_val] = get(new_val, new_val)
        return [get(num, num) for num in nums]