class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False]*101
        for b in bulbs:
            on[b] = not on[b]
        return [i for i, x in enumerate(on) if x]