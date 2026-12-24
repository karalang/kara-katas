# LeetCode #2617 bench -- Python: the star arm (breadth-first search
# over sorted lists of unvisited columns per row and rows per column,
# sliced by bisection) on 24 random grids of 128 by 128 from the LCG
# at seed 2617, values 0..24 drawn row by row, each grid's
# dimensions and answer folded into the checksum.

from bisect import bisect_right
from collections import deque


def minimum_visited_cells(grid):
    m, n = len(grid), len(grid[0])
    rows = [list(range(n)) for _ in range(m)]
    cols = [list(range(m)) for _ in range(n)]
    dist = [[-1] * n for _ in range(m)]
    rows[0].remove(0)
    cols[0].remove(0)
    dist[0][0] = 1
    queue = deque([(0, 0)])
    while queue:
        i, j = queue.popleft()
        if i == m - 1 and j == n - 1:
            return dist[i][j]
        reach = grid[i][j]
        row = rows[i]
        lo = bisect_right(row, j)
        hi = bisect_right(row, min(j + reach, n - 1))
        right = row[lo:hi]
        del row[lo:hi]
        for c in right:
            cols[c].remove(i)
            dist[i][c] = dist[i][j] + 1
            queue.append((i, c))
        col = cols[j]
        lo = bisect_right(col, i)
        hi = bisect_right(col, min(i + reach, m - 1))
        down = col[lo:hi]
        del col[lo:hi]
        for r in down:
            rows[r].remove(j)
            dist[r][j] = dist[i][j] + 1
            queue.append((r, j))
    return -1


seed = 2617


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    check = 0
    for _ in range(24):
        g = [[next_random() % 25 for _ in range(128)] for _ in range(128)]
        got = minimum_visited_cells(g)
        check = fold(fold(fold(check, 128), 128), got)
    print(f"24 random cases: checksum {check}")


main()
