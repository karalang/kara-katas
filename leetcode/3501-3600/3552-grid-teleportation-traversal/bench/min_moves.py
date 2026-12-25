#!/usr/bin/env python3
# LeetCode #3552 bench -- Python: the
# star arm (0-1 BFS with a deque,
# per-letter portal lists, each letter
# teleporting at most once) on 200
# grids of 120x120 generated in the
# loop from the LCG (seed 3552). Each
# cell draws once: 15 draws in 100 are
# walls, 2 are portals with the letter
# taken from the draw over 'A'..'Z',
# the rest are open; the start and
# goal cells are forced open after
# their draws. Generation is inside
# the timed region. The checksum folds
# in every answer as check = (check *
# 131 + got + 2) % 1000000007.

from collections import deque


def min_moves(matrix):
    cells = [list(row) for row in matrix]
    m = len(cells)
    n = len(cells[0])
    portals = [[] for _ in range(26)]
    for i in range(m):
        for j in range(n):
            ch = cells[i][j]
            if "A" <= ch <= "Z":
                portals[ord(ch) - 65].append(
                    i * n + j)
    dist = [-1] * (m * n)
    dist[0] = 0
    used = [False] * 26
    queue = deque([0])
    while queue:
        u = queue.popleft()
        d = dist[u]
        if u == m * n - 1:
            return d
        i, j = divmod(u, n)
        ch = cells[i][j]
        if "A" <= ch <= "Z" and not used[
                ord(ch) - 65]:
            used[ord(ch) - 65] = True
            for v in portals[ord(ch) - 65]:
                if dist[v] < 0 or dist[v] > d:
                    dist[v] = d
                    queue.appendleft(v)
        for x, y in ((i - 1, j), (i + 1, j),
                     (i, j - 1), (i, j + 1)):
            if 0 <= x < m and 0 <= y < n \
                    and cells[x][y] != "#":
                v = x * n + y
                if dist[v] < 0 or dist[v] > d + 1:
                    dist[v] = d + 1
                    queue.append(v)
    return dist[m * n - 1]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    size = 120
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    seed = 3552
    check = 0
    for _case in range(200):
        grid = []
        for i in range(size):
            row = []
            for j in range(size):
                seed, r = next_random(seed)
                if r % 100 < 15:
                    ch = "#"
                elif r % 100 < 17:
                    ch = letters[(r // 100) % 26]
                else:
                    ch = "."
                if (i == 0 and j == 0) or (
                        i == size - 1
                        and j == size - 1):
                    ch = "."
                row.append(ch)
            grid.append("".join(row))
        got = min_moves(grid)
        check = (check * 131 + got + 2) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
