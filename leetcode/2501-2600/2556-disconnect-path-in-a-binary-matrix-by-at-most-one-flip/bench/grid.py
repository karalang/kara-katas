# LeetCode #2556 bench, Python: the ★ arm (two greedy walks, the first
# zeroing its cells) over 30 grids of 300 by 300, 40 passes.
import sys

sys.setrecursionlimit(10000)


def walk(grid, i, j):
    m, n = len(grid), len(grid[0])
    if i == m - 1 and j == n - 1:
        return True
    grid[i][j] = 0
    return (i + 1 < m and grid[i + 1][j] == 1 and walk(grid, i + 1, j)) or (
        j + 1 < n and grid[i][j + 1] == 1 and walk(grid, i, j + 1)
    )


def is_possible_to_cut_path(grid):
    grid = [row[:] for row in grid]
    return not walk(grid, 0, 0) or not walk(grid, 0, 0)


seed = 2556


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


SIZE = 300
grids = [[[1 if next_random() % 100 < 92 else 0 for _ in range(SIZE)] for _ in range(SIZE)] for _ in range(30)]
for g in grids:
    g[0][0] = 1
    g[SIZE - 1][SIZE - 1] = 1
n = len(grids)
check = 0
for p in range(40):
    for g in grids:
        for _ in range(SIZE // 4):
            i, j = next_random() % SIZE, next_random() % SIZE
            if 0 < i + j < 2 * SIZE - 2:
                g[i][j] = 0
    start = check % n
    for i in range(n):
        a = is_possible_to_cut_path(grids[(start + i) % n])
        check = (check * 31 + (2 if a else 1) + p) % 1000000007
print(f"40 passes over 30 grids of 300 by 300: checksum {check}")
