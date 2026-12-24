#!/usr/bin/env python3
# LeetCode #2371 bench -- Python: the star arm (sort cells by
# value, rank = max(row_max, col_max) + 1) on 20000 random cases
# from the LCG: grids 1..12 by 1..12 holding a shuffled 1..m*n.


def minimize_maximum(grid):
    m = len(grid)
    if m == 0:
        return []
    n = len(grid[0])
    cells = sorted((grid[r][c], r, c) for r in range(m) for c in range(n))
    row_max = [0] * m
    col_max = [0] * n
    ans = [[0] * n for _ in range(m)]
    for value, r, c in cells:
        rank = max(row_max[r], col_max[c]) + 1
        ans[r][c] = rank
        row_max[r] = rank
        col_max[c] = rank
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2371
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        m = 1 + r % 12
        seed, r = next_random(seed)
        n = 1 + r % 12
        k = m * n
        vals = list(range(1, k + 1))
        for i in range(k - 1, 0, -1):
            seed, r = next_random(seed)
            j = r % (i + 1)
            vals[i], vals[j] = vals[j], vals[i]
        grid = [[vals[row * n + c] for c in range(n)] for row in range(m)]
        for row in minimize_maximum(grid):
            for got in row:
                check = (check * 131 + got) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
