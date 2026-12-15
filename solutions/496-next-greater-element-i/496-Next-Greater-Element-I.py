class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        d={}
        for n in nums2:
            while stack and stack[-1]<n:
                d[stack.pop()]=n
            stack.append(n)
        for n in stack:
            d[n]=-1
        return [d[n] for n in nums1]