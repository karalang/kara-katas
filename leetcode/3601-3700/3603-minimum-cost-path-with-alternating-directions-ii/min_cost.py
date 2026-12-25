#!/usr/bin/env python3
# LeetCode #3603: Minimum Cost Path with
# Alternating Directions II -- Python
# mirror of the star arm, a rolling-row
# dynamic program. Entering (i, j) costs
# (i + 1) * (j + 1); the walk starts by
# entering (0, 0) and paying 1, moves
# right or down on odd-numbered seconds,
# and must wait on even-numbered seconds,
# paying wait[i][j]. No wait is paid at
# the start or at the destination, so a
# path pays the entry cost of every cell
# on it plus the wait cost of every
# intermediate cell. f(i, j), the cheapest
# amount paid on entering (i, j), is
# (i + 1) * (j + 1) plus the cheaper of
# f(i - 1, j) + wait[i - 1][j] and
# f(i, j - 1) + wait[i][j - 1], the wait
# term dropped when the predecessor is
# the start; one row of dp rolled in
# place holds both predecessors. The
# answer is f(m - 1, n - 1). Degenerate
# inputs (m < 1, n < 1, or a wait grid
# whose shape is not m by n) answer -1;
# the 1x1 grid answers 1. The output is
# byte-identical to the Kara arms.


def min_cost(m, n, wait):
    if m < 1 or n < 1 or len(wait) != m:
        return -1
    for i in range(m):
        if len(wait[i]) != n:
            return -1
    inf = 1000000000000
    dp = [inf] * n
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                dp[j] = 1
                continue
            best = inf
            if i > 0:
                w = 0 if i == 1 and j == 0 \
                    else wait[i - 1][j]
                best = min(best, dp[j] + w)
            if j > 0:
                w = 0 if i == 0 and j == 1 \
                    else wait[i][j - 1]
                best = min(best, dp[j - 1] + w)
            dp[j] = best + (i + 1) * (j + 1)
    return dp[n - 1]


def fold(check, ans):
    return (check * 131 + ans + 2) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    cases = [
        (1, 2, [[1, 2]]),
        (2, 2, [[3, 5], [2, 4]]),
        (2, 3, [[6, 1, 4], [3, 2, 5]]),
        (1, 1, [[7]]),
        (2, 1, [[5], [9]]),
        (1, 3, [[0, 10, 0]]),
        (3, 1, [[0], [10], [0]]),
        (2, 2, [[0, 0], [0, 0]]),
        (2, 2, [[0, 0], [100, 0]]),
        (2, 2, [[0, 100], [0, 0]]),
        (3, 3, [[0, 0, 0], [0, 0, 0],
                [0, 0, 0]]),
        (3, 3, [[0, 0, 0], [0, 100, 0],
                [0, 0, 0]]),
        (1, 2, [[100, 100]]),
        (3, 2, [[1, 9], [9, 1], [1, 1]]),
        (0, 2, []),
        (2, 0, [[], []]),
        (-1, 2, [[1, 2]]),
        (2, 2, [[1, 2], [3]]),
        (3, 2, [[1, 2], [3, 4]]),
    ]
    print(" ".join(str(min_cost(m, n, wait))
                   for m, n, wait in cases))
    big = 0
    for m in range(1, 11):
        for n in range(1, 11):
            wait = [[(i * 13 + j * 29 + m * 3
                      + n * 5) % 40
                     for j in range(n)]
                    for i in range(m)]
            big = fold(big, min_cost(m, n, wait))
    print(f"big case: checksum {big}")
    rng = Lcg(3603)
    check = 0
    for _ in range(1000):
        m = 1 + rng.next() % 6
        n = 1 + rng.next() % 6
        wait = [[rng.next() % 31
                 for _j in range(n)]
                for _i in range(m)]
        check = fold(check, min_cost(m, n, wait))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
