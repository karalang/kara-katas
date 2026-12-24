#!/usr/bin/env python3
# LeetCode #2174: Remove All Ones With Row and Column Flips II --
# Python mirror of the star arm: breadth-first search over bitmask
# states. The ones still standing are one mask, bit r * cols + c
# for cell (r, c); each cell has a clear mask of its whole row and
# column, and choosing a cell that currently holds a 1 moves from
# state s to s & ~clear[cell]. BFS from the starting mask reaches
# the empty mask first at the fewest operations.

from collections import deque


def remove_ones(grid):
    rows = len(grid)
    cols = len(grid[0])
    cells = rows * cols
    start = 0
    clear = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                start |= 1 << (r * cols + c)
            mask = 0
            for cc in range(cols):
                mask |= 1 << (r * cols + cc)
            for rr in range(rows):
                mask |= 1 << (rr * cols + c)
            clear.append(mask)
    dist = [-1] * (1 << cells)
    dist[start] = 0
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state == 0:
            return dist[state]
        for cell in range(cells):
            if state & (1 << cell):
                nxt = state & ~clear[cell]
                if dist[nxt] < 0:
                    dist[nxt] = dist[state] + 1
                    queue.append(nxt)
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_grid(seed):
    # a random grid within the constraints: 1..4 rows and 1..4
    # columns, trimmed so rows * cols <= 15, each cell a one with
    # chance one half
    seed, r = next_random(seed)
    rows = 1 + r % 4
    seed, r = next_random(seed)
    cols = 1 + r % 4
    if rows * cols > 15:
        cols = 15 // rows
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            seed, r = next_random(seed)
            row.append(r % 2)
        grid.append(row)
    return seed, grid


def main():
    shown = [
        remove_ones([[1, 1], [1, 0]]),
        remove_ones([[1, 0], [0, 1]]),
        remove_ones([[0, 0, 0]]),
        remove_ones([[1, 1, 1], [1, 0, 1], [0, 1, 0]]),
        remove_ones([[0, 1, 1, 0], [0, 0, 0, 0], [0, 0, 1, 0]]),
        remove_ones([[0]]),
        remove_ones([[1]]),
        remove_ones([[0, 1, 0], [1, 1, 1], [0, 1, 0]]),
        remove_ones([[1, 1, 1], [1, 1, 1], [1, 1, 1]]),
        remove_ones([[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
        remove_ones([[1] * 5 for _ in range(3)]),
        remove_ones([[1] * 15]),
        remove_ones([[1] for _ in range(15)]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every one of the 512 binary 3 by 3 grids
    check = 0
    total = 0
    for mask in range(512):
        grid = [[(mask >> (r * 3 + c)) & 1 for c in range(3)] for r in range(3)]
        got = remove_ones(grid)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"all 512 3x3 grids: {total} operations, checksum {check}")
    seed = 2174
    check = 0
    total = 0
    for _ in range(2000):
        seed, grid = random_grid(seed)
        got = remove_ones(grid)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random grids: {total} operations, checksum {check}")


if __name__ == "__main__":
    main()
