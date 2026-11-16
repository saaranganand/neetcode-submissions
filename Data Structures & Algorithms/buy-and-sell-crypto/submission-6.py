class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        l = 0
        r = 1

        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
                continue
            profit = prices[r] - prices[l]
            maxP = max(maxP, profit)
            r += 1
        
        return maxP
            
