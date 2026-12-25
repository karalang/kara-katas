#!/usr/bin/env python3
# LeetCode #3552: Grid Teleportation
# Traversal -- Python mirror of the
# star arm: 0-1 BFS over the cells
# with a deque. A step to a
# four-neighbour costs 1 and a
# teleport costs 0, so teleport
# targets go to the front of the
# deque and walked-to cells to the
# back. Portal cells are indexed once
# into 26 per-letter lists of flat
# cell ids; the first time any cell
# of a letter is popped its distance
# is the cheapest entry to that
# letter, so every mate is teleported
# to at that distance and the letter
# is consumed. Output is
# byte-identical to the Kara arms.

from collections import deque


def min_moves(matrix):
    if not matrix:
        return -1
    cells = [list(row) for row in matrix]
    m = len(cells)
    n = len(cells[0])
    if n == 0:
        return -1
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


def random_case(seed):
    seed, draw = next_random(seed)
    m = 1 + draw % 6
    seed, draw = next_random(seed)
    n = 1 + draw % 6
    grid = []
    for i in range(m):
        row = []
        for j in range(n):
            seed, draw = next_random(seed)
            r = draw % 12
            if r < 2:
                ch = "#"
            elif r < 5:
                ch = "ABC"[r - 2]
            else:
                ch = "."
            if i == 0 and j == 0 and ch == "#":
                ch = "."
            row.append(ch)
        grid.append("".join(row))
    return seed, grid


def fold_check(check, got):
    return (check * 131 + got + 2) % 1000000007


def main():
    cases = [
        ["A..", ".A.", "..."],
        [".#...", ".#.#.", ".#.#.", "...#."],
        ["."],
        ["A"],
        ["#"],
        ["..", ".."],
        [".#", ".."],
        [".#", "#."],
        ["..", ".#"],
        ["A.", ".A"],
        [".A", "A."],
        ["A#", "#A"],
        ["B#", "#A"],
        [".B.", "##B", "..."],
        ["....."],
        [".#..."],
        ["A...A"],
        ["..A.."],
        ["A", ".", "A"],
        ["..", ".A"],
        ["ABC", "DEF", "GHI"],
        ["A####", ".#B##", ".A.##",
         "####.", "...B."],
    ]
    shown = [min_moves(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for code in range(19683):
        rest = code
        grid = []
        for i in range(3):
            row = []
            for j in range(3):
                ch = ".#A"[rest % 3]
                rest //= 3
                if i == 0 and j == 0 and ch == "#":
                    ch = "."
                row.append(ch)
            grid.append("".join(row))
        big = fold_check(big, min_moves(grid))
    print(f"big case: checksum {big}")
    seed = 3552
    check = 0
    for _case in range(1000):
        seed, grid = random_case(seed)
        check = fold_check(check, min_moves(grid))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
