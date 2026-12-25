#!/usr/bin/env python3
# Bench for LeetCode #3592: the star arm on
# 10000 cases of n = 100 (the constraint
# ceiling), generated in the loop: for case
# c, denomination d is a coin when (d * 37 +
# c * 101) % 11 < 3 (about 27 of the 100
# denominations, a different set per case),
# its ways are computed with the coin-outer
# knapsack, and every tenth case has its
# last entry bumped by one, which either
# forces a coin 100 or makes the case
# impossible, depending on whether 100 was
# already a coin. Generation is inside the
# timed region for every implementation, so
# the generation knapsack and the star arm's
# reconstruction knapsack do comparable work.
# The sink folds every answer list as check =
# (check * 131 + (len + 1)) % 1000000007 and
# then check = (check * 131 + coin) %
# 1000000007 per coin, and prints "10000
# cases: checksum N".


def find_coins(num_ways):
    n = len(num_ways)
    dp = [0] * (n + 1)
    dp[0] = 1
    coins = []
    for i in range(1, n + 1):
        gap = num_ways[i - 1] - dp[i]
        if gap == 1:
            coins.append(i)
            for a in range(i, n + 1):
                dp[a] += dp[a - i]
        elif gap != 0:
            return []
    return coins


def main():
    check = 0
    for c in range(10000):
        dp = [0] * 101
        dp[0] = 1
        for d in range(1, 101):
            if (d * 37 + c * 101) % 11 < 3:
                for a in range(d, 101):
                    dp[a] += dp[a - d]
        ways = dp[1:]
        if c % 10 == 9:
            ways[99] += 1
        got = find_coins(ways)
        check = (check * 131 + len(got) + 1) % 1000000007
        for coin in got:
            check = (check * 131 + coin) % 1000000007
    print(f"10000 cases: checksum {check}")


if __name__ == "__main__":
    main()
