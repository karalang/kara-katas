#!/usr/bin/env python3
# Bench for LeetCode #3665: the star
# arm on 100 cases generated in the
# loop. Each case is a 100x100 binary
# grid with cell values drawn from the
# LCG seeded 3665 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- a cell a
# mirror when draw % 3 == 0, row by
# row, continuing across cases, with
# the start and destination corners
# cleared after drawing. Every case
# runs the full push sweep over both
# entry tables; there is no early exit,
# so every case does the full work
# whether or not many paths survive.
# Generation is inside the timed region
# for every implementation. The sink
# folds every answer as check = (check
# * 131 + ans) % 1000000007 and prints
# "100 cases: checksum N".


def unique_paths(grid):
    m = len(grid)
    n = len(grid[0])
    right = [0] * (m * n)
    down = [0] * (m * n)
    right[1] = 1
    down[n] = 1
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                continue
            idx = i * n + j
            if grid[i][j] == 1:
                if i + 1 < m:
                    down[idx + n] = (down[idx + n]
                                     + right[idx]) \
                        % 1000000007
                if j + 1 < n:
                    right[idx + 1] = (right[idx + 1]
                                      + down[idx]) \
                        % 1000000007
            else:
                ways = (right[idx] + down[idx]) \
                    % 1000000007
                if j + 1 < n:
                    right[idx + 1] = (right[idx + 1]
                                      + ways) \
                        % 1000000007
                if i + 1 < m:
                    down[idx + n] = (down[idx + n]
                                     + ways) \
                        % 1000000007
    return (right[m * n - 1] + down[m * n - 1]) \
        % 1000000007


def main():
    state = 3665
    check = 0
    for _case in range(100):
        grid = []
        for _i in range(100):
            row = []
            for _j in range(100):
                state = (state * 1103515245
                         + 12345) % 2147483648
                draw = state // 65536
                row.append(1 if draw % 3 == 0
                           else 0)
            grid.append(row)
        grid[0][0] = 0
        grid[99][99] = 0
        ans = unique_paths(grid)
        check = (check * 131 + ans) % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
