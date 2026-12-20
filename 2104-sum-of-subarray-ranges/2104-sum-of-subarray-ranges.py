class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        st = []

        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] < nums[i]):
                j = st.pop()
                k = st[-1] if st else -1
                ans += nums[j] * (j - k) * (i - j)
            st.append(i)

        st = []
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] > nums[i]):
                j = st.pop()
                k = st[-1] if st else -1
                ans -= nums[j] * (j - k) * (i - j)
            st.append(i)

        return ans