# LeetCode #2556: Disconnect Path in a Binary Matrix by at Most One Flip
# -- Python mirror of the ★ arm (grid.kara): two greedy walks, the first
# zeroing every cell it visits.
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


fixed = [
    [[1, 1, 1], [1, 0, 0], [1, 1, 1]],
    [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
    [[1]],
    [[1, 1]],
    [[1], [1], [1]],
    [[1, 0], [0, 1]],
    [[1, 1], [1, 1]],
    [[1, 1, 0], [0, 1, 1]],
]
for grid in fixed:
    print(f"{grid} -> {str(is_possible_to_cut_path(grid)).lower()}")
for count, most, percent in [(3000, 5, 85), (30, 40, 92)]:
    cut = 0
    check = 0
    for _ in range(count):
        m = next_random() % most + 1
        n = next_random() % most + 1
        grid = [[1 if next_random() % 100 < percent else 0 for _ in range(n)] for _ in range(m)]
        grid[0][0] = 1
        grid[m - 1][n - 1] = 1
        answer = is_possible_to_cut_path(grid)
        if answer:
            cut += 1
        check = (check * 31 + (2 if answer else 1)) % 1000000007
    print(f"{count} grids of up to {most} by {most}: {cut} can be cut, checksum {check}")
