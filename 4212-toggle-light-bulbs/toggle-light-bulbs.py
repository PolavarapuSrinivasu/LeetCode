class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        result = []

        for val in bulbs:
            freq[val] = freq.get(val, 0) + 1

        for k,v in freq.items():
            if v % 2 != 0:
                result.append(k)

        return sorted(result)
