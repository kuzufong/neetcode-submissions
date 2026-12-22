class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = 0
        left_min = float('inf')
        max_profit = 0
        for i in range(0, len(prices) - 1):
            if (prices[i] < left_min):
                left_min = prices[i]
            profit = prices[i+1] - left_min
            max_profit = max(max_profit, profit)
            
        return max(0, max_profit)