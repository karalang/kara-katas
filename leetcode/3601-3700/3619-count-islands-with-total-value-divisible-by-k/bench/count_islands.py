#!/usr/bin/env python3
# Bench for LeetCode #3619: the
# star arm on 50 queries, each a
# 250x400 grid (100000 cells, the
# constraint ceiling) generated in
# the loop from the LCG seeded
# 3619 -- state = (state *
# 1103515245 + 12345) %
# 2147483648, draw = state / 65536
# -- continuing across queries.
# Each cell draws once: water when
# draw % 5 < 2, otherwise 1 +
# (draw / 5) % 1000000, so about
# three fifths of the grid is land
# in large islands with values
# across the whole constraint
# range. Then k is one more draw,
# 1 + draw % 97. Generation is
# inside the timed region for
# every implementation. The sink
# folds every answer as check =
# (check * 131 + ans + 1) %
# 1000000007 and prints "50 cases:
# checksum N".


def count_islands(grid, k):
    m = len(grid)
    n = len(grid[0])
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    seen = [False] * (m * n)
    ans = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] <= 0 or seen[i * n + j]:
                continue
            sum_mod = 0
            stack = [i * n + j]
            seen[i * n + j] = True
            while stack:
                cur = stack.pop()
                x = cur // n
                y = cur % n
                sum_mod = (sum_mod
                           + grid[x][y] % k) % k
                for d in dirs:
                    a = x + d[0]
                    b = y + d[1]
                    if (0 <= a < m and 0 <= b < n
                            and grid[a][b] > 0
                            and not seen[a * n + b]):
                        seen[a * n + b] = True
                        stack.append(a * n + b)
            if sum_mod == 0:
                ans += 1
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3619)
    check = 0
    for _q in range(50):
        grid = []
        for _i in range(250):
            row = []
            for _j in range(400):
                r = rng.next()
                if r % 5 < 2:
                    row.append(0)
                else:
                    row.append(1 + (r // 5)
                               % 1000000)
            grid.append(row)
        k = 1 + rng.next() % 97
        check = (check * 131
                 + count_islands(grid, k) + 1) \
            % 1000000007
    print(f"50 cases: checksum {check}")


if __name__ == "__main__":
    main()
