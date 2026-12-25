# LeetCode #3567: Minimum Absolute
# Difference in Sliding Submatrix --
# Python mirror of the star arm: a
# sorted set per window. For each k x
# k submatrix, the distinct values in
# ascending order are sorted({...});
# the smallest gap between neighbours
# in that list is the minimum absolute
# difference between distinct values,
# since the closest pair in sorted
# order is adjacent. An all-equal
# window leaves one distinct value and
# the answer stays 0. Output is
# byte-identical to the Kara arms.

def min_abs_diff(grid, k):
    m = len(grid)
    n = len(grid[0])
    ans = []
    for i in range(m - k + 1):
        row = []
        for j in range(n - k + 1):
            vals = sorted({grid[i + di][j + dj]
                           for di in range(k)
                           for dj in range(k)})
            best = 0
            for t in range(1, len(vals)):
                gap = vals[t] - vals[t - 1]
                if best == 0 or gap < best:
                    best = gap
                if best == 1:
                    break
            row.append(best)
        ans.append(row)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    m = 2 + draw % 7
    seed, draw = next_random(seed)
    n = 2 + draw % 7
    seed, draw = next_random(seed)
    k = 2 + draw % (min(m, n) - 1)
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            seed, draw = next_random(seed)
            row.append(draw % 21 - 10)
        grid.append(row)
    return seed, grid, k


def big_grid(seed):
    grid = []
    for _i in range(30):
        row = []
        for _j in range(30):
            seed, draw = next_random(seed)
            row.append(draw % 2001 - 1000)
        grid.append(row)
    return seed, grid


def fold_grid(check, ans):
    for row in ans:
        for got in row:
            check = (check * 131 + got) % 1000000007
    return check


def main():
    cases = [
        [[1, 8], [3, -2]],
        [[3, -1]],
        [[1, -2, 3], [2, 3, 5]],
        [[5, 5], [5, 5]],
        [[7]],
        [[-100000, 100000], [100000, -100000]],
        [[1, 2, 4, 8]],
        [[10], [0], [-10]],
        [[0, 3, 6], [1, 4, 7], [2, 5, 8]],
        [[0, 3, 6], [1, 4, 7], [2, 5, 8]],
        [[1, 1, 10], [2, 2, 20]],
        [[0, 100], [49, 51]],
        [[-5, -4], [100, 101]],
        [[3, 3, 3], [3, 4, 3]],
        [[4, 4, 4], [4, 4, 4], [4, 4, 4]],
        [[1, 10, 20], [2, 11, 21], [3, 12, 22]],
        [[0, 5, 9, 20], [3, 8, 14, 25]],
        [[0, 3], [5, 8], [9, 14], [20, 25]],
        [[1, 100, 2], [50, 51, 52]],
        [[0, 60], [59, 120]],
        [[-3, 7], [-3, 7]],
    ]
    ks = [2, 1, 2, 2, 1, 2, 1, 1, 3, 2, 2,
          2, 2, 2, 3, 3, 2, 2, 2, 2, 2]
    shown = []
    for grid, k in zip(cases, ks):
        for row in min_abs_diff(grid, k):
            shown.extend(row)
    print(" ".join(str(x) for x in shown))
    seed = 1234567
    big = 0
    for _idx in range(12):
        seed, grid = big_grid(seed)
        big = fold_grid(big, min_abs_diff(grid, 6))
    print(f"big case: checksum {big}")
    seed = 3567
    check = 0
    for _case in range(1000):
        seed, grid, k = random_case(seed)
        check = fold_grid(check, min_abs_diff(grid, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
