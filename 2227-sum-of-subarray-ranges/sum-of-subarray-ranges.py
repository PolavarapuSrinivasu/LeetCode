class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        sum = 0

        for i in range(len(nums)):
            maxi = nums[i]
            mini = nums[i]
            for j in range(i + 1, len(nums)):
                maxi = max(maxi, nums[j])
                mini = min(mini, nums[j])

                sum += maxi - mini

        return sum


        