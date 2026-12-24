class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        prev = prices[0] # save first price

        for i in range(1, len(prices)):
            price = prices[i]

            # compare today's price with yesterday's
            if price > prev:
                # sell stock gives (price - prev) profit
                profit += price - prev

            # keep today's price for future
            prev = price

        return profit