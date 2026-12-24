#!/usr/bin/env python3
# LeetCode #2174 bench -- Python: the star arm (breadth-first
# search over bitmask states, a clear mask per cell, distance
# table of 2^(rows * cols) entries) on 100000 random grids from
# the LCG: 1..4 rows and 1..4 columns, trimmed so rows * cols
# <= 15, each cell a one with chance one half.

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
    seed = 2174
    check = 0
    for _ in range(100000):
        seed, grid = random_grid(seed)
        got = remove_ones(grid)
        check = (check * 131 + got) % 1000000007
    print(f"100000 random grids: checksum {check}")


if __name__ == "__main__":
    main()
