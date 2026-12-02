# LeetCode #3148 -- the ★ arm's mirror: a path's score is its last cell
# less its first, so each cell's best is itself less the least cell of
# the rectangle up and to its left, not counting itself.


def max_score(grid):
    m = len(grid)
    n = len(grid[0])
    none = None
    least = [[none] * n for _ in range(m)]
    best = None
    for i in range(m):
        for j in range(n):
            candidates = []
            if i > 0:
                candidates.append(least[i - 1][j])
            if j > 0:
                candidates.append(least[i][j - 1])
            if candidates:
                before = min(candidates)
                score = grid[i][j] - before
                best = score if best is None else max(best, score)
                least[i][j] = min(before, grid[i][j])
            else:
                least[i][j] = grid[i][j]
    return best



seed = 3148


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    shapes = [(316, 316), (2, 50000), (50000, 2), (100, 1000), (1000, 100), (250, 400)]
    grids = []
    for m, n in shapes:
        grid = []
        for _ in range(m):
            row = []
            for _ in range(n):
                a = next_random()
                b = next_random()
                row.append(1 + (a * 32768 + b) % 100000)
            grid.append(row)
        grids.append(grid)
    check = 0
    for _ in range(20):
        for grid in grids:
            check = (check * 31 + max_score(grid) + 100000) % 1000000007
    print(f"6 grids of 10^5 cells, 20 rounds: checksum {check}")


main()
