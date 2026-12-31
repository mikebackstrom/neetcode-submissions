class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        l, r, maximum = 0, 1, 0
        if prices[r] > prices[l]:
            profit = prices[r] - prices[l]
        else:
            profit = 0
        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
                r += 1
            else:
                profit = prices[r] - prices[l]
                r += 1
            maximum = max(maximum, profit)
        return maximum