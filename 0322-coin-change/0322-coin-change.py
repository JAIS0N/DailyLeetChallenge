class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # Store minimum coins required for each amount.
        memo = {}

        def dfs(remaining):

            # No additional coins are needed.
            if remaining == 0:
                return 0

            # Invalid combination.
            if remaining < 0:
                return float("inf")

            # Reuse a previously calculated result.
            if remaining in memo:
                return memo[remaining]

            # Initially, no valid combination exists.
            minCoins = float("inf")

            # Try every available coin.
            for coin in coins:

                # Count the selected coin and solve
                # the remaining amount recursively.
                result = 1 + dfs(remaining - coin)

                # Keep the minimum result.
                minCoins = min(minCoins, result)

            # Store the calculated answer.
            memo[remaining] = minCoins

            return memo[remaining]

        # Start with the original target amount.
        answer = dfs(amount)

        # Return -1 if making the amount is impossible.
        if answer == float("inf"):
            return -1

        return answer