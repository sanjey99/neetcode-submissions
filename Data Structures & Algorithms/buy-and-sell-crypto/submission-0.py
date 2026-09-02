#input is array of prices , each is price
#output is int which is maxprofit of selling the stock so need to subtract cost

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        profit = 0
        while r < len(prices):
            cur_profit = prices[r] - prices[l]
            if cur_profit > profit:
                profit = cur_profit
            if prices[r] < prices[l]:
                l = r
            r += 1
            
            
        return profit
