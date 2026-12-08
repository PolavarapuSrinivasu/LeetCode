class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        size = len(nums)
        prefix_sum = [0] * size
        idx = 0
        mini = float('inf')

        sum = 0
        for i in range(size):
            sum += nums[i]
            prefix_sum[i] = sum

        for i in range(size):
            avg1 = prefix_sum[i]//(i+1)
            if i == size - 1:
                avg2 = 0
            else:
                avg2 = (prefix_sum[size-1] - prefix_sum[i])//(size - i - 1)

            diff = abs(avg1 - avg2)

            if mini > diff:
                mini = diff
                idx = i

        return idx


        