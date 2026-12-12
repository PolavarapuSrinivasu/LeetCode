class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(reverse = True)

        if len(nums) - nums.count(0) < 2:
            return 0

        i = 0
        j = len(nums) - 1

        pro = []

        while len(pro) < 2:
            if abs(nums[i]) > abs(nums[j]):
                pro.append(nums[i])
                i += 1

            else:
                pro.append(nums[j])
                j -= 1

        if (pro[0] > 0 and pro[1] > 0) or (pro[0] < 0 and pro[1] < 0):
            val = 100000
        else:
            val = -100000

        return pro[0] * pro[1] * val
