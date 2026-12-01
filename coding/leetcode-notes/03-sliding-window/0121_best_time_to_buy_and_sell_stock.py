"""
LC 121 - Best Time to Buy and Sell Stock - Easy
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Pattern:    sliding window / one-pass greedy (running minimum)
Complexity: O(n) time, O(1) space

Problem:
Given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day,
maximize profit by choosing a single day to buy one stock and a different future day to sell it.
Return the maximum profit achievable, or `0` if no profit is possible.

Hints:
1. Brute force checks every `(buy, sell)` pair with `i < j` in O(n²) time.
2. To sell on day `j` for maximum profit, the best buy day must be the minimum price seen in `[0..j-1]`.
3. Maintain a running `cheapest` price and update `max_p` in a single left-to-right pass.

Key logic:
- Optimal (Running Minimum / Sliding Window): Track the lowest buy price encountered so far
  (`cheapest`). For each day's `price`, either update `cheapest` if a new low is found, or
  check if selling today (`price - cheapest`) beats `max_p` (O(n) time, O(1) space).

Pitfalls / follow-ups:
- Must buy before selling (`i < j`), so `max(prices) - min(prices)` fails when the maximum
  appears before the minimum (e.g., `[7, 6, 4, 3, 1]` must return `0`).
- Empty or single-day price lists return `0`.
- Follow-up (LC 122 · Best Time to Buy and Sell Stock II): If multiple transactions are allowed,
  sum every positive upward step `max(0, prices[i] - prices[i - 1])`.
"""


class Solution:
    # Optimal (Running Minimum): O(n) time, O(1) space
    def maxProfit(self, prices: list[int]) -> int:
        # buy and sell
        # return the biggest sum of two number in list, without distruct the order

        # thinking negatively, means i<j, which has max(p[j]-p[1])

        if not prices:
            return 0

        cheapest = prices[0]
        max_p = 0

        for price in prices:
            if price < cheapest:
                cheapest = price
            elif price - cheapest > max_p:
                max_p = price - cheapest

        return max_p


def test_best_time_to_buy_and_sell_stock():
    sol = Solution()
    assert sol.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert sol.maxProfit([7, 6, 4, 3, 1]) == 0
    assert sol.maxProfit([2, 4, 1]) == 2
    assert sol.maxProfit([]) == 0