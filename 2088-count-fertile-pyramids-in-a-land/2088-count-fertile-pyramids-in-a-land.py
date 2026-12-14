class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        if len(grid) < 2 or len(grid[0]) < 3:
            return 0

        masks = [int("".join(map(str, r)), 2) for r in grid]
        bit_count = int.bit_count

        def run(cur):
            total = 0
            while len(cur) > 1:
                cur = [a & b & (b << 1) & (b >> 1) for a, b in zip(cur, cur[1:])]
                s = sum(map(bit_count, cur))
                if not s:
                    break
                total += s
            return total

        return run(masks) + run(masks[::-1])