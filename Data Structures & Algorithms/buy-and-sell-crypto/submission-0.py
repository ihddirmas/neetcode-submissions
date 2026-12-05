class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low_price , max_profit = float("inf"), 0
        for price in prices:
            low_price = min(low_price, price)
            max_profit = max(max_profit, price - low_price)
        return max_profit