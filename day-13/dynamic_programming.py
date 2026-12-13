"""Day 13: dynamic programming - coin change and climbing stairs.

Two classic DP problems:
- coin_change: fewest coins needed to make an amount (unbounded coins).
- climb_stairs: number of ways to climb n stairs taking 1 or 2 steps.
"""


def coin_change(coins, amount):
    """Return the fewest coins that sum to amount, or -1 if impossible.

    dp[x] = fewest coins needed to make x. For each amount we try every
    coin that fits and keep the best previous result plus one.
    """
    if amount < 0:
        return -1
    unreachable = amount + 1  # larger than any real answer
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


def climb_stairs(n):
    """Return the number of ways to climb n stairs with 1- or 2-step moves.

    ways[i] = ways[i - 1] + ways[i - 2], keeping only the last two values.
    """
    if n <= 0:
        return 0
    prev, curr = 1, 1  # ways to reach step 0 and step 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


def main():
    # coin_change self-tests
    assert coin_change([1, 2, 5], 11) == 3      # 5 + 5 + 1
    assert coin_change([2], 3) == -1            # cannot make 3 from 2s
    assert coin_change([1], 0) == 0             # no coins needed
    assert coin_change([1, 2, 5], 100) == 20    # twenty 5s
    assert coin_change([], 5) == -1             # no coins at all
    assert coin_change([3, 4], 6) == 2          # 3 + 3 beats greedy 4 + ?

    # climb_stairs self-tests
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2                 # 1+1, 2
    assert climb_stairs(3) == 3                 # 1+1+1, 1+2, 2+1
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    assert climb_stairs(0) == 0

    print("All tests passed.")
    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("climb_stairs(10) =", climb_stairs(10))


if __name__ == "__main__":
    main()
