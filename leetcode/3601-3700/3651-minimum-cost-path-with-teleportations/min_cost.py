#!/usr/bin/env python3
# LeetCode #3651: Minimum Cost Path
# with Teleportations -- Python mirror
# of the star arm. Layered dynamic
# programming over the teleport count:
# dp[cell] is the cheapest cost of
# reaching the cell having used a fixed
# number of teleports, settled by one
# row-major sweep relaxing each cell
# from its top and left neighbours.
# Landing on a cell by teleport costs
# the cheapest dp[source] over sources
# worth at least the destination;
# sorting the cells by value once and
# sweeping from the dearest down with a
# running minimum, equal values grouped
# before seeding, computes every
# landing cost in one pass. The answer
# is the cheapest destination label
# over layers 0..k. An empty grid
# answers -1; a negative k is treated
# as no teleports. The output is
# byte-identical to the Kara arms.


def relax(grid, dp):
    m = len(grid)
    n = len(grid[0])
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                continue
            idx = i * n + j
            best = 4000000000
            if i > 0 and dp[idx - n] < best:
                best = dp[idx - n]
            if j > 0 and dp[idx - 1] < best:
                best = dp[idx - 1]
            if (best < 4000000000
                    and best + grid[i][j]
                    < dp[idx]):
                dp[idx] = best + grid[i][j]


def min_cost(grid, k):
    if not grid or not grid[0]:
        return -1
    m = len(grid)
    n = len(grid[0])
    teleports = max(k, 0)
    cells = sorted(
        (grid[i][j], i * n + j)
        for i in range(m)
        for j in range(n))
    dp = [4000000000] * (m * n)
    dp[0] = 0
    relax(grid, dp)
    ans = dp[m * n - 1]
    for _t in range(teleports):
        ndp = [4000000000] * (m * n)
        best = 4000000000
        p = len(cells)
        while p > 0:
            q = p - 1
            while (q > 0
                    and cells[q - 1][0]
                    == cells[p - 1][0]):
                q -= 1
            for r in range(q, p):
                if dp[cells[r][1]] < best:
                    best = dp[cells[r][1]]
            for r in range(q, p):
                ndp[cells[r][1]] = best
            p = q
        relax(grid, ndp)
        dp = ndp
        if dp[m * n - 1] < ans:
            ans = dp[m * n - 1]
    return ans


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    grid = [[(i * 7 + j * 11 + t * 5) % 13
             for j in range(6)]
            for i in range(6)]
    return grid, t % 5


def random_case(rng):
    m = 2 + rng.next() % 3
    n = 2 + rng.next() % 3
    k = rng.next() % 4
    grid = [[rng.next() % 10
             for _j in range(n)]
            for _i in range(m)]
    return grid, k


def main():
    cases = [
        ([[1, 3, 3], [2, 5, 4],
          [4, 3, 5]], 2),
        ([[1, 2], [2, 3], [3, 4]], 1),
        ([[5]], 0),
        ([[1, 2], [3, 4]], 0),
        ([[1, 2], [3, 4]], 1),
        ([[5, 1], [1, 5]], 1),
        ([[1, 100], [100, 2]], 1),
        ([[1, 100], [100, 2]], 0),
        ([[0, 0], [0, 0]], 0),
        ([[0, 5], [5, 0]], 1),
        ([[2, 3], [4, 5]], 10),
        ([[5, 100, 100, 9],
          [100, 100, 100, 20],
          [5, 9, 100, 100],
          [100, 100, 100, 20]], 3),
        ([[5, 100, 100, 9],
          [100, 100, 100, 20],
          [5, 9, 100, 100],
          [100, 100, 100, 20]], 2),
        ([[3, 100], [100, 3]], 1),
        ([[3, 100], [100, 4]], 1),
        ([[10000, 10000],
          [10000, 10000]], 0),
        ([[10000, 10000],
          [10000, 10000]], 1),
        ([[1, 2, 3, 4]], 0),
        ([[1], [2], [3]], 1),
        ([[5, 100, 100, 5]], 1),
        ([[1, 50, 2], [50, 50, 3]], 1),
        ([[1, 3, 3], [2, 5, 4],
          [4, 3, 5]], 10),
        ([[0, 10], [10, 10]], 1),
        ([[9, 8], [7, 6]], 1),
    ]
    print(" ".join(str(min_cost(g, k))
                   for g, k in cases))
    big = 0
    for t in range(200):
        g, k = big_case(t)
        big = fold(big, min_cost(g, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3651)
    check = 0
    for _ in range(1000):
        g, k = random_case(rng)
        check = fold(check, min_cost(g, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
