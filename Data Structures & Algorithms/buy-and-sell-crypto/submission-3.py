class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowestSoFar, maxProfitSoFar = float('inf'), 0
        
        for today in prices:
            maxProfitSoFar = max(today - lowestSoFar, maxProfitSoFar)
            lowestSoFar = min(lowestSoFar, today)

        return maxProfitSoFar
