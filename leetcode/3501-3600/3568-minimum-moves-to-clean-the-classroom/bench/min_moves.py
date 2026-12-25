#!/usr/bin/env python3
# LeetCode #3568 bench -- Python: the
# star arm (breadth-first search over
# (cell, collected-litter mask) with
# best-energy dominance, directions
# up, right, down, left) on 100 grids
# of 12x12 generated in the loop from
# the LCG (seed 3568): energy uniform
# in 7..12, the 144 cells shuffled by
# Fisher-Yates draws, the start and 10
# litter placed on the first eleven
# shuffled cells, and each remaining
# cell an obstacle with probability
# 2/10, a reset with probability 1/10,
# else empty. Generation is inside the
# timed region for every
# implementation. The sink folds each
# answer as check = (check * 131 + got
# + 1) % 1000000007, the +1 keeping -1
# answers distinct in the fold.

from collections import deque

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def min_moves(classroom, energy):
    if not classroom or not classroom[0]:
        return -1
    m = len(classroom)
    n = len(classroom[0])
    kind = [0] * (m * n)
    litter = [-1] * (m * n)
    start = -1
    nl = 0
    for i in range(m):
        for j in range(n):
            cell = i * n + j
            ch = classroom[i][j]
            if ch == "S":
                kind[cell] = 1
                start = cell
            elif ch == "L":
                kind[cell] = 2
                litter[cell] = nl
                nl += 1
            elif ch == "R":
                kind[cell] = 3
            elif ch == "X":
                kind[cell] = 4
    if nl == 0:
        return 0
    if start < 0:
        return -1
    full = (1 << nl) - 1
    best = [-1] * ((m * n) << nl)
    queue = deque()
    best[start << nl] = energy
    queue.append((start, 0, energy, 0))
    while queue:
        cell, mask, e, d = queue.popleft()
        if mask == full:
            return d
        if e == 0:
            continue
        r, c = divmod(cell, n)
        for dr, dc in DIRS:
            x, y = r + dr, c + dc
            if 0 <= x < m and 0 <= y < n:
                v = x * n + y
                if kind[v] == 4:
                    continue
                nmask = mask
                if kind[v] == 2:
                    nmask = mask | (1 << litter[v])
                ne = energy if kind[v] == 3 else e - 1
                idx = (v << nl) | nmask
                if best[idx] >= ne:
                    continue
                best[idx] = ne
                queue.append((v, nmask, ne, d + 1))
    return -1


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3568)
    check = 0
    for _ in range(100):
        energy = 7 + rng.next() % 6
        cells = list(range(144))
        i = 143
        while i > 0:
            j = rng.next() % (i + 1)
            cells[i], cells[j] = cells[j], cells[i]
            i -= 1
        grid = [["."] * 12 for _ in range(12)]
        grid[cells[0] // 12][cells[0] % 12] = "S"
        for v in range(10):
            cell = cells[1 + v]
            grid[cell // 12][cell % 12] = "L"
        for idx in range(11, 144):
            cell = cells[idx]
            draw = rng.next() % 10
            if draw < 2:
                grid[cell // 12][cell % 12] = "X"
            elif draw == 2:
                grid[cell // 12][cell % 12] = "R"
        rows = ["".join(row) for row in grid]
        got = min_moves(rows, energy)
        check = (check * 131 + got + 1) % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
