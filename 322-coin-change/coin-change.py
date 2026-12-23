class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # dp[i] = min coins required to make i
        # init amount + 1 bc worst case takes (amount + 1) $1 coins
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0 # 0 coins to make $0

        for amt in range(1, amount + 1):
            for c in coins:
                if c <= amt:
                    dp[amt] = min(dp[amt], dp[amt - c] + 1)
                    # min of (how many coins to make amt - c + 1 coin)
        
        if dp[amount] != amount + 1:
            return dp[amount]
        return -1
