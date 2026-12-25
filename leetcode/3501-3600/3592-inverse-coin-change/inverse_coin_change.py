#!/usr/bin/env python3
# LeetCode #3592: Inverse Coin Change --
# Python mirror of the star arm: reconstruct
# the denominations greedily from small to
# large, maintaining dp[a] = combinations
# summing to a from the coins found so far.
# At amount i the only undecided denomination
# that can affect it is i itself, worth
# exactly one extra way, so a gap of one
# forces coin i (and the unbounded-knapsack
# update), a gap of zero excludes it, and any
# other gap is impossible ([]). The all-zero
# input answers [], the empty coin set. The
# output is byte-identical to the Kara arms.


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


def fold_list(check, got):
    check = (check * 131 + len(got) + 1) % 1000000007
    for coin in got:
        check = (check * 131 + coin) % 1000000007
    return check


def show(got):
    return "[" + ",".join(str(x) for x in got) + "]"


def ways_from_coins(coins, n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for coin in coins:
        for a in range(coin, n + 1):
            dp[a] += dp[a - coin]
    return dp[1:]


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 9
    coins = [c for c in range(1, n + 1)
             if rng.next() % 3 == 0]
    ways = ways_from_coins(coins, n)
    if rng.next() % 4 == 0:
        idx = rng.next() % n
        if rng.next() % 2 == 0:
            ways[idx] += 1
        elif ways[idx] > 0:
            ways[idx] -= 1
        else:
            ways[idx] += 1
    return ways


def main():
    cases = [
        [0, 1, 0, 2, 0, 3, 0, 4, 0, 5],
        [1, 2, 2, 3, 4],
        [1, 2, 3, 4, 15],
        [0],
        [1],
        [2],
        [0, 0, 0, 0],
        [0, 0, 1],
        [1, 1, 1, 1],
        [1, 2, 3, 4, 5, 7],
        [0, 0, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 1, 2, 2, 2, 2, 2, 4],
        [1, 2, 2, 3, 5],
        [0, 2],
        [1, 0],
        [0, 1, 1],
        [1, 2, 3, 5, 7, 10, 13, 18, 23, 30],
        [0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 2],
        [0, 1, 0, 2, 0, 3, 0, 4, 0, 6],
        [],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 2],
    ]
    print(" ".join(show(find_coins(c)) for c in cases))
    big = 0
    for code in range(729):
        ways = []
        rest = code
        for _ in range(6):
            ways.append(rest % 3)
            rest //= 3
        big = fold_list(big, find_coins(ways))
    print(f"big case: checksum {big}")
    rng = Lcg(3592)
    check = 0
    for _ in range(1000):
        check = fold_list(check, find_coins(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
