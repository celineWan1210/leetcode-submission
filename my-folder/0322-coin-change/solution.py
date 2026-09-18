class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # set to largest
        minCoins = [amount + 1] * (amount + 1)
        minCoins[0] = 0

        for x in range(len(minCoins)):
            for c in coins:
                # filter out smaller than c 
                if x - c >= 0:
                    # update the min compare to previous
                    minCoins[x] = min(minCoins[x], 1 + minCoins[x-c])

        # if still the largest value means its no match (infiseable case) so make it -1
        return minCoins[amount] if minCoins[amount] != amount + 1 else -1
