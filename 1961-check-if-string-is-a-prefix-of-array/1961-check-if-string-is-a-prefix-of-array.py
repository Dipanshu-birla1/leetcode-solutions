class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        return any(''.join(words[:i]) == s for i in range(1, len(words) + 1))