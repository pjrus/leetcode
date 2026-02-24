# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         buyPrice = prices[0]
#         maxProfit = 0
#         for i in range(1, len(prices)):
#             #buying comes first
#             if prices[i] < buyPrice:
#                 buyPrice = prices[i]
#             else: 
#                 maxProfit = max(prices[i] - buyPrice, maxProfit)
        
#         return maxProfit


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        sellPrice = prices[-1]
        maxProfit = 0
        for i in range(len(prices)-1,-1,-1):
            if prices[i] > sellPrice:
                sellPrice = prices[i]
            else:
                maxProfit = max(sellPrice - prices[i], maxProfit)
        return maxProfit
