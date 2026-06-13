class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n == 1:
            return 0
        
        i, j = 0, 1
        max_profit = 0

        while j < n:
            if prices[j] < prices[i]:
                i = j
            else:
                max_profit = max(max_profit, prices[j] - prices[i])
            j += 1
        
        return max_profit