class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        res = 3
        l = 0
        prev = nums[1]
        d = prev - nums[0]
        r = 2

        while r < n:
            cur = nums[r]
            d2 = cur - prev
            if d2 == d:
                prev = cur
                r += 1
                continue

            two_d = d + d
            if r + 1 < n and (nums[r + 1] - prev) == two_d:
                i = r + 2
                i_prev = nums[r + 1]
                while i < n and nums[i] - i_prev == d:
                    i_prev = nums[i]
                    i += 1
                if i - l > res:
                    res = i - l
                if i > r + 2:
                    l = r + 1
                    r = i
                    prev = i_prev
                    if n - l + 2 <= res:
                        return res
                    continue
            elif l > 1 and (nums[l] - nums[l - 2]) == two_d:
                if r - l + 2 > res:
                    res = r - l + 2
            else:
                if r - l + 1 > res:
                    res = r - l + 1

            d = d2
            l = r - 1
            prev = cur
            if n - l + 2 <= res:
                return res
            r += 1

        if l > 1 and (nums[l] - nums[l - 2]) == d + d:
            if n - l + 2 > res:
                res = n - l + 2
        else:
            tail = n - l + (1 if l > 0 else 0)
            if tail > res:
                res = tail

        return res