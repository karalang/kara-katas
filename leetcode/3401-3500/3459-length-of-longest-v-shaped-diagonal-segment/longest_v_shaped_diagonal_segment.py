#!/usr/bin/env python3
# LeetCode #3459: Length of Longest V-Shaped Diagonal
# Segment -- Python mirror of the star arm: iterative
# dynamic programming over (cell, direction, turned,
# phase). The four diagonal directions are listed
# clockwise -- down-right, down-left, up-left, up-right --
# so the clockwise turn from direction d is (d + 1) % 4.
# dp[turned][dir][phase][cell] is the longest run starting
# at that cell moving in dir (turn already spent if turned
# is 1), the cell itself holding 2 for phase 0 and 0 for
# phase 1, alternating thereafter; sweeping cells opposite
# to dir, turned layer first, computes each state after its
# successors. The answer starts a segment at each 1 and
# steps into an unturned phase-0 state.

DR = [1, 1, -1, -1]
DC = [1, -1, -1, 1]


def len_of_v_diagonal(grid):
    if not grid or not grid[0]:
        return 0
    n = len(grid)
    m = len(grid[0])
    cells = n * m
    dp = [0] * (16 * cells)
    for turned in range(2):
        t = 1 - turned
        for dir in range(4):
            cw = (dir + 1) % 4
            rows = range(n - 1, -1, -1) if DR[dir] > 0 else range(n)
            cols = range(m - 1, -1, -1) if DC[dir] > 0 else range(m)
            for r in rows:
                for c in cols:
                    for phase in range(2):
                        expected = 2 if phase == 0 else 0
                        if grid[r][c] == expected:
                            best = 0
                            nr, nc = r + DR[dir], c + DC[dir]
                            if 0 <= nr < n and 0 <= nc < m:
                                v = dp[((t * 4 + dir) * 2 + (1 - phase)) * cells
                                       + nr * m + nc]
                                if v > best:
                                    best = v
                            if t == 0:
                                tr, tc = r + DR[cw], c + DC[cw]
                                if 0 <= tr < n and 0 <= tc < m:
                                    v = dp[((1 * 4 + cw) * 2 + (1 - phase)) * cells
                                           + tr * m + tc]
                                    if v > best:
                                        best = v
                            dp[((t * 4 + dir) * 2 + phase) * cells + r * m + c] \
                                = 1 + best
    ans = 0
    for r in range(n):
        for c in range(m):
            if grid[r][c] == 1:
                ans = max(ans, 1)
                for dir in range(4):
                    nr, nc = r + DR[dir], c + DC[dir]
                    if 0 <= nr < n and 0 <= nc < m:
                        v = 1 + dp[((0 * 4 + dir) * 2 + 0) * cells + nr * m + nc]
                        if v > ans:
                            ans = v
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_value(seed):
    seed, r = next_random(seed)
    v = r % 5
    return seed, (1 if v == 0 else 2 if v % 2 == 1 else 0)


def big_grid():
    grid = [[2] * 500 for _ in range(500)]
    for i in range(250):
        grid[i][i] = 1 if i == 0 else 2 if i % 2 == 1 else 0
    for k in range(1, 250):
        pos = 249 + k
        grid[249 + k][249 - k] = 2 if pos % 2 == 1 else 0
    return grid


def main():
    shown = [
        len_of_v_diagonal([[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]),
        len_of_v_diagonal([[2, 2, 2, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]),
        len_of_v_diagonal([[1, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 0]]),
        len_of_v_diagonal([[1]]),
        len_of_v_diagonal([[0]]),
        len_of_v_diagonal([[2]]),
        len_of_v_diagonal([[1, 2], [2, 0]]),
        len_of_v_diagonal([[1, 0], [0, 2]]),
        len_of_v_diagonal([[2, 2, 2, 2, 2], [2, 2, 2, 2, 2], [1, 2, 2, 2, 0], [2, 2, 2, 2, 2], [2, 2, 0, 2, 2]]),
        len_of_v_diagonal([[1, 2, 2, 2], [2, 2, 2, 2], [2, 2, 0, 2], [2, 2, 2, 2]]),
        len_of_v_diagonal([[2, 0, 2], [2, 1, 2], [2, 2, 0]]),
        len_of_v_diagonal([[1, 2, 0], [2, 2, 2], [0, 2, 2]]),
        len_of_v_diagonal([[2, 2, 1], [2, 2, 2], [2, 0, 2]]),
        len_of_v_diagonal([[1, 1], [1, 1]]),
        len_of_v_diagonal([[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
        len_of_v_diagonal([[2, 0, 2, 0], [0, 2, 0, 2], [2, 0, 1, 0], [0, 2, 0, 2]]),
    ]
    print(" ".join(str(x) for x in shown))
    print(f"big case: {len_of_v_diagonal(big_grid())}")
    # 2000 random cases: 1..8 rows and columns, values
    # drawn as in random_value.
    seed = 3459
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        m = 1 + r % 8
        grid = []
        for _i in range(n):
            row = []
            for _j in range(m):
                seed, v = random_value(seed)
                row.append(v)
            grid.append(row)
        check = fold_check(check, len_of_v_diagonal(grid))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
