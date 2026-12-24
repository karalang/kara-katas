#!/usr/bin/env python3
# LeetCode #3429: Paint House IV
# -- Python mirror of the star arm: DP over
# equidistant pairs, the state being one of the 6
# ordered colour pairs (left, right) with
# left != right. Moving one pair inward, both
# colours must differ from the previous pair's
# colours on their own side; the innermost pair's
# left != right is the centre adjacency. Odd n
# paints the middle house the one colour different
# from both innermost colours, n = 1 takes the
# cheapest colour, and n = 0 answers 0.

PAIRS = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]


def min_cost(n, cost):
    if n == 0:
        return 0
    if n == 1:
        return min(cost[0])
    m = n // 2
    dp = [cost[0][a] + cost[n - 1][b] for a, b in PAIRS]
    for i in range(1, m):
        dp = [
            cost[i][a]
            + cost[n - 1 - i][b]
            + min(
                dp[p]
                for p, (pa, pb) in enumerate(PAIRS)
                if pa != a and pb != b
            )
            for a, b in PAIRS
        ]
    if n % 2 == 1:
        return min(
            dp[s] + cost[m][3 - a - b]
            for s, (a, b) in enumerate(PAIRS)
        )
    return min(dp)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_cost(4, [[3, 5, 7], [6, 2, 9], [4, 8, 1], [7, 3, 5]]),
        min_cost(6, [[2, 4, 6], [5, 3, 8], [7, 1, 9], [4, 6, 2], [3, 5, 7], [8, 2, 4]]),
        min_cost(0, []),
        min_cost(1, [[5, 1, 9]]),
        min_cost(2, [[1, 100, 100], [100, 1, 100]]),
        min_cost(2, [[0, 0, 0], [0, 0, 0]]),
        min_cost(4, [[1, 9, 9], [1, 9, 9], [1, 9, 9], [1, 9, 9]]),
        min_cost(4, [[1, 9, 9], [9, 1, 9], [9, 9, 1], [1, 9, 9]]),
        min_cost(2, [[-5, 0, 0], [0, -5, 0]]),
        min_cost(2, [[100000, 100000, 100000], [100000, 100000, 100000]]),
        min_cost(4, [[2, 2, 2], [2, 2, 2], [2, 2, 2], [2, 2, 2]]),
        min_cost(3, [[1, 2, 3], [1, 2, 3], [1, 2, 3]]),
        min_cost(6, [[3, 1, 2], [2, 3, 1], [1, 2, 3], [3, 1, 2], [2, 3, 1], [1, 2, 3]]),
        min_cost(4, [[10, 1, 10], [1, 10, 1], [10, 1, 10], [1, 10, 1]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: n = 12 houses with
    # cost[i][j] = ((7i + 13j) % 17) + 1.
    big = [[(7 * i + 13 * j) % 17 + 1 for j in range(3)] for i in range(12)]
    print(f"big case: {min_cost(12, big)}")
    # 2000 random cases: n even in 2..8, costs in
    # 0..100000.
    seed = 3429
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 * (1 + r % 4)
        cost = []
        for _i in range(n):
            row = []
            for _j in range(3):
                seed, r = next_random(seed)
                row.append(r % 100001)
            cost.append(row)
        check = fold_check(check, min_cost(n, cost))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
