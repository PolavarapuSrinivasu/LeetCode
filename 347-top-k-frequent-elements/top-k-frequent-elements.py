class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for val in nums:
            freq[val] = freq.get(val, 0) + 1

        freq = sorted(freq.items(), key = lambda x : x[1],reverse = True)

        print(freq)

        result = []
        i = 0

        while i < k:
            result.append(freq[i][0])
            i += 1

        return result

