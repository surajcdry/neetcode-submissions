class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # left = minimum, right = maximum

        ans = 0
        l, r = 0, 1

        while r < len(prices):
            if prices[l] < prices[r]: # profitable?
                profit = prices[r] - prices[l]
                ans = max(ans, profit)
                r += 1
            # not profitable, so which to move?
            elif prices[r] < prices[l]:
                l, r = r, r + 1
            else: 
                r += 1

        return ans