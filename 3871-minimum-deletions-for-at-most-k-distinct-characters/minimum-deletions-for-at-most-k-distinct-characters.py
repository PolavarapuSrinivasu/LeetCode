class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for val in s:
            freq[val] = freq.get(val, 0) + 1

        freq = sorted(freq.items(), key = lambda x : x[1])

        result = 0

        size = len(freq) - k

        for i in range(size):
            result += freq[i][1]

        return result