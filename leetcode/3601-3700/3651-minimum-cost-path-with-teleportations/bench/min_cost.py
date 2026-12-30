#!/usr/bin/env python3
# Bench for LeetCode #3651: the star
# arm on 60 cases generated in the
# loop. Each case is an 80x80 grid --
# the constraint ceiling -- with k = 10
# teleports, cell values drawn from the
# LCG seeded 3651 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- as draw %
# 10000, row by row, continuing across
# cases. Every case sorts the 6400
# cells by value once, then runs eleven
# layers (the no-teleport layer and one
# per teleport), each a
# descending-value teleport sweep plus
# a row-major relaxation sweep; there
# is no early exit, so every case does
# the full work whether or not a
# teleport happens to reach the
# destination for free. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans)
# % 1000000007 and prints "60 cases:
# checksum N".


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


def main():
    state = 3651
    check = 0
    for _case in range(60):
        grid = []
        for _i in range(80):
            row = []
            for _j in range(80):
                state = (state * 1103515245
                         + 12345) % 2147483648
                row.append(
                    (state // 65536) % 10000)
            grid.append(row)
        ans = min_cost(grid, 10)
        check = (check * 131 + ans) % 1000000007
    print(f"60 cases: checksum {check}")


if __name__ == "__main__":
    main()
