# 14 · Dynamic Programming

**When to use:** minimum or maximum ways/items to reach a target sum or amount using reusable items, or optimal substructure with overlapping subproblems

**Picture:** A row of sticky notes from `0` to `amount`—each note records the fewest coins needed so far, reusing smaller notes instead of re-solving from scratch.

**Template:**
```python
dp = [amount + 1] * (amount + 1)
dp[0] = 0

for target in range(1, amount + 1):
    for coin in coins:
        if target - coin >= 0 and dp[target - coin] != amount + 1:
            dp[target] = min(dp[target], 1 + dp[target - coin])
```

**Typical Complexity:** `O(amount * len(coins))` time, `O(amount)` space

[All patterns](../README.md) · [Open notebook](14-dynamic-prog.ipynb)

**Problems:**
- [x] [LC 118 · Pascal's Triangle](14-dynamic-prog.ipynb)
- [x] [LC 322 · Coin Change](14-dynamic-prog.ipynb)

**Common mistakes:**
- Using greedy largest-coin-first (fails when smaller coins combine to fewer total coins, e.g., `coins=[1, 3, 4], amount=6` → `3 + 3` is 2 coins vs `4 + 1 + 1` is 3 coins)
- Forgetting `amount == 0` (0 coins) or returning a float instead of an int

---

## LC 322 · Coin Change (Medium)

**Pattern:** dynamic programming (bottom-up 1D table / top-down memoization)

**Key logic:**
- Bottom-up (`dp[target]`): Initialize `dp[0] = 0` and `dp[1..amount] = amount + 1` (unreachable). For each `target` from `1` to `amount` and each `coin`, update `dp[target] = min(dp[target], 1 + dp[target - coin])` when `target - coin >= 0` and `dp[target - coin]` is reachable.
- Top-down (`dfs(rem) + memo`): Start at `rem = amount`, recurse on `rem - coin` (`0` if `rem == 0`, `-1` if `rem < 0`), and cache results in `memo` so overlapping sub-amounts are computed once.

**Complexity:** O(amount * len(coins)) time, O(amount) space.

**Pitfalls / follow-ups:**
- Return `-1` if `amount` cannot be formed (`dp[amount] == amount + 1` or `dfs(amount) == -1`).
- Watch recursion depth on large `amount` values if using top-down recursion.

---

**Code + tests:** [`14-dynamic-prog.ipynb`](14-dynamic-prog.ipynb)
