class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, ans = 0, 0

        for r in range(len(prices)):
            if prices[l] > prices[r]:
                l = r
            
            ans = max(prices[r] - prices[l], ans)

        return ans