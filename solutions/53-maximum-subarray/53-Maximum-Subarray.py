class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res = cur_sum = nums[0]
        for x in nums[1:]:
            cur_sum = x + max(cur_sum, 0)
            res = max(res, cur_sum)
        return res
        