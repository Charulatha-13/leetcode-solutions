class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[[]]
        for i in nums:
            res+=[j +[i] for j in res]
        return res
        