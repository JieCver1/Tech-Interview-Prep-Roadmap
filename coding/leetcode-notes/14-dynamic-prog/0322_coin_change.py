"""
LC 0322 - Coin Change - Medium
https://leetcode.com/problems/coin-change/
Pattern:    Dynamic Programming (Unbounded Knapsack / Min Coins)
Complexity: O(amount * len(coins)) time, O(amount) space (optimal) | O(amount * len(coins)) time, O(amount) space (original)
Problem: Given an integer array coins of different denominations and an integer amount, return the fewest number of coins needed to make up that amount (or -1 if impossible).
Hints:
1. Largest-coin-first greedy can fail when a smaller combination uses fewer coins (e.g., coins=[1, 3, 4], amount=6 -> [3, 3] is 2 coins vs [4, 1, 1] is 3 coins).
2. Think bottom-up: if you know the fewest coins to make every smaller amount x - coin, you can compute the answer for x.
Key logic:
* Optimal (bottom-up 1D DP): Let dp[x] be the minimum coins to reach amount x. For each amount from 1 to amount, try every coin c <= x and update dp[x] = min(dp[x], dp[x - c] + 1).
* Original version: Attempted greedy coin division and remainder reduction with recursive/iterative remainder search rather than exploring smaller sub-amounts with DP.
Pitfalls / follow-ups:
* amount == 0 always requires 0 coins, even if coins is empty.
* Use amount + 1 (not float('inf') issues) as "unreachable", and return -1 if dp[amount] > amount.
* Use integer division // rather than / so the returned coin count is an int.
"""

from typing import List


class Solution:
    # 1. Top-Down DP (Recursion + Memoization): O(amount * len(coins)) time, O(amount) space
    def coinChange_top_down(self, coins: List[int], amount: int) -> int:
        # 0 coins are needed to reach amount 0
        if amount == 0:
            return 0
        # If there are no coins and amount > 0, it is impossible
        if not coins:
            return -1

        # Cache results: memo[rem] = fewest coins needed for remaining amount `rem`
        memo: dict[int, int] = {}

        def dfs(rem: int) -> int:
            # Base case 1: exact match -> 0 more coins needed
            if rem == 0:
                return 0
            # Base case 2: overshot the target -> invalid path (-1)
            if rem < 0:
                return -1
            # Already computed this remainder -> reuse saved answer immediately
            if rem in memo:
                return memo[rem]

            best = float("inf")
            # Try picking each coin as the next step toward 0
            for coin in coins:
                sub_coins = dfs(rem - coin)
                # Only use this branch if `rem - coin` can actually be formed
                if sub_coins != -1:
                    # +1 counts the current `coin` we just picked
                    best = min(best, sub_coins + 1)

            # Save -1 if no coin led to a valid solution; otherwise save minimum count
            memo[rem] = -1 if best == float("inf") else int(best)
            return memo[rem]

        return dfs(amount)

    # 2. Bottom-Up DP (1D Table): O(amount * len(coins)) time, O(amount) space
    def coinChange_bottom_up(self, coins: List[int], amount: int) -> int:
        # 0 coins are needed to reach amount 0
        if amount == 0:
            return 0
        # If there are no coins and amount > 0, it is impossible
        if not coins:
            return -1

        # Sentinel value larger than any valid answer (max possible coins is `amount` using 1s)
        unreachable = amount + 1
        # dp[x] = fewest coins needed to make amount `x`
        dp = [unreachable] * (amount + 1)
        # Base case: 0 coins needed to make 0
        dp[0] = 0

        # Solve smaller amounts first so `dp[x - coin]` is already ready when we need `dp[x]`
        for target in range(1, amount + 1):
            for coin in coins:
                # Check that `coin` doesn't exceed `target` and `target - coin` is reachable
                if target - coin >= 0 and dp[target - coin] != unreachable:
                    # Compare current best for `target` vs. (1 coin + best way to make `target - coin`)
                    dp[target] = min(dp[target], 1 + dp[target - coin])

        return dp[amount] if dp[amount] != unreachable else -1


def test_coin_change():
    sol = Solution()
    assert sol.coinChange([1, 2, 5], 11) == 3
    assert sol.coinChange([2], 3) == -1
    assert sol.coinChange([1], 0) == 0
    assert sol.coinChange([1, 3, 4], 6) == 2
    assert sol.coinChange_recursive([1, 2, 5], 11) == 3