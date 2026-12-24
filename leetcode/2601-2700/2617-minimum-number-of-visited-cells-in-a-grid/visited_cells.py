# LeetCode #2617: Minimum Number of Visited Cells in a Grid -- the
# mirror of visited_cells.kara. A breadth-first search where the
# unvisited cells are kept in one sorted list of columns per row and
# one sorted list of rows per column; from (i, j) the reachable
# unvisited cells are the slice of each list inside the reach, found
# by bisection, and each cell taken out of one list is taken out of
# the other too, so every cell is removed once.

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


def show(g):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in r) + "]" for r in g) + "]"


def main():
    fixed = [
        [[3, 4, 2, 1], [4, 2, 3, 1], [2, 1, 0, 0], [2, 4, 0, 0]],
        [[3, 4, 2, 1], [4, 2, 1, 1], [2, 1, 1, 0], [3, 4, 1, 0]],
        [[2, 1, 0], [1, 0, 0]],
        [[0]],
        [[1, 0]],
        [[0, 1]],
        [[2, 0, 0]],
        [[1, 1], [1, 0]],
    ]
    for g in fixed:
        print(f"{show(g)} -> {minimum_visited_cells(g)}")
    total = check = 0
    for _ in range(12):
        g = [[next_random() % 9 for _ in range(48)] for _ in range(48)]
        got = minimum_visited_cells(g)
        total += got
        check = fold(fold(fold(check, 48), 48), got)
    print(f"big sweep: 12 grids of 48 by 48: total {total}, checksum {check}")
    total = check = 0
    for _ in range(2000):
        m = next_random() % 8 + 1
        n = next_random() % 8 + 1
        g = [[next_random() % 5 for _ in range(n)] for _ in range(m)]
        got = minimum_visited_cells(g)
        total += got
        check = fold(fold(fold(check, m), n), got)
    print(f"2000 random grids: total {total}, checksum {check}")


main()
