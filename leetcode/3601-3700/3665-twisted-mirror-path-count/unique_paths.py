#!/usr/bin/env python3
# LeetCode #3665: Twisted Mirror Path
# Count -- mirror of the star arm. An
# m x n binary grid, start (0, 0) and
# destination (m - 1, n - 1) both 0.
# Move only right or down; entering a
# mirror cell (1) deflects the walk:
# arriving moving right forces the
# next step down, arriving moving down
# forces it right. A deflection that
# would exit the grid kills that path,
# and a path cannot end on a mirror.
# Count the paths that reach the
# destination, modulo 1000000007, by
# push dynamic programming over two
# entry tables: right[cell] counts
# arrivals moving right, down[cell]
# arrivals moving down. An empty cell
# pools both entries and pushes the
# pool right and down; a mirror crosses
# them. An empty grid, a mirror start
# or a mirror destination answers 0; a
# lone empty cell answers 1. The
# output is byte-identical to the Kara
# arms.


def unique_paths(grid):
    if len(grid) == 0 or len(grid[0]) == 0:
        return 0
    m = len(grid)
    n = len(grid[0])
    if grid[0][0] == 1 or grid[m - 1][n - 1] == 1:
        return 0
    if m == 1 and n == 1:
        return 1
    right = [0] * (m * n)
    down = [0] * (m * n)
    if n > 1:
        right[1] = 1
    if m > 1:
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
    grid = [[1 if (i * 3 + j * 7 + t * 5) % 4 == 0
             else 0 for j in range(7)]
            for i in range(7)]
    grid[0][0] = 0
    grid[6][6] = 0
    return grid


def random_case(rng):
    m = 2 + rng.next() % 4
    n = 2 + rng.next() % 4
    grid = [[1 if rng.next() % 3 == 0 else 0
             for _ in range(n)]
            for _ in range(m)]
    grid[0][0] = 0
    grid[m - 1][n - 1] = 0
    return grid


def main():
    cases = [
        [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
        [[0, 0], [0, 0]],
        [[0, 1, 1], [1, 1, 0]],
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[0, 1], [1, 0]],
        [[0, 1], [0, 0]],
        [[0, 0], [1, 0]],
        [[0, 1, 0], [0, 0, 0]],
        [[0, 0, 1], [0, 0, 0], [0, 0, 0]],
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
        [[0, 1, 1, 0], [0, 0, 0, 0]],
        [[0, 0], [0, 0], [0, 0], [0, 0]],
        [[0, 0, 0, 0], [0, 0, 0, 0]],
        [[0, 1, 0, 0], [0, 1, 0, 0],
         [0, 0, 0, 0]],
        [[0, 0, 0], [1, 1, 0], [0, 0, 0]],
        [[0, 1], [0, 1], [0, 0]],
        [[0, 0, 1], [0, 0, 1], [0, 0, 0]],
        [[0, 1, 0], [1, 0, 0], [0, 0, 0]],
        [[0, 0, 0, 0], [0, 1, 1, 0],
         [0, 1, 0, 0], [0, 0, 0, 0]],
        [[0]],
        [[0, 0, 0]],
        [[0], [0], [0]],
        [[0, 1, 0]],
        [[0], [1], [0]],
        [[0, 1, 1, 1, 0], [0, 0, 0, 0, 0]],
        [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0], [0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0]],
    ]
    print(" ".join(str(unique_paths(g))
                   for g in cases))
    big = 0
    for t in range(200):
        big = fold(big, unique_paths(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3665)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     unique_paths(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
