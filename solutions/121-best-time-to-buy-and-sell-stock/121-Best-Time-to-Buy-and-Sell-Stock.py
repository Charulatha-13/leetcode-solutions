class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minp=prices[0]
        maxp=0
        for x in prices:
            minp=min(minp,x)
            profit=x-minp
            maxp=max(maxp,profit)
        return maxp
        