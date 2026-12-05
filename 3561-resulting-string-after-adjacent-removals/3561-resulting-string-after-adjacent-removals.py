class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if st and (ord(c) - ord(st[-1])) % 26 in (1, 25):
                st.pop()
            else:
                st.append(c)
        return ''.join(st)