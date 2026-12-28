class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheap= prices[0]
        best= 0

        for price in prices:
            cheap= min(cheap,price)
            best= max(best, (price-cheap))
        return best    

        