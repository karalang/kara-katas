#!/usr/bin/env python3
# LeetCode #3568: Minimum Moves to
# Clean the Classroom -- Python mirror
# of the star arm: breadth-first
# search over (cell, collected-litter
# mask) with best-energy dominance.
# The grid is parsed once into flat
# kind codes (0 empty, 1 start, 2
# litter, 3 reset, 4 obstacle) and a
# litter index per litter cell; the
# queue holds (cell, mask, energy
# left, moves) in the same order as
# the Kara star arm (directions up,
# right, down, left), and a state is
# pruned when the same (cell, mask)
# was already enqueued with at least
# as much energy left. Moving costs
# one energy; entering a reset refills
# to full even when that was the last
# unit, and collecting the last litter
# with the last unit counts because
# the full mask is checked before the
# energy test. The harness below is
# the identical generation, so the
# output is byte-identical to the Kara
# arms.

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


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    shapes = [(2, 2), (2, 3), (3, 2), (3, 3),
              (2, 4), (4, 2), (1, 5), (5, 1)]
    m, n = shapes[rng.next() % 8]
    total = m * n
    cap = min(total - 1, 3)
    nl = rng.next() % (cap + 1)
    energy = 1 + rng.next() % 6
    cells = list(range(total))
    i = total - 1
    while i > 0:
        j = rng.next() % (i + 1)
        cells[i], cells[j] = cells[j], cells[i]
        i -= 1
    grid = [["."] * n for _ in range(m)]
    grid[cells[0] // n][cells[0] % n] = "S"
    for v in range(nl):
        cell = cells[1 + v]
        grid[cell // n][cell % n] = "L"
    for idx in range(1 + nl, total):
        cell = cells[idx]
        draw = rng.next() % 10
        if draw < 2:
            grid[cell // n][cell % n] = "X"
        elif draw == 2:
            grid[cell // n][cell % n] = "R"
    return ["".join(row) for row in grid], energy


def main():
    cases = [
        (["S.", "XL"], 2),
        (["LS", "RL"], 4),
        (["L.S", "RXL"], 3),
        (["S"], 1),
        (["SL"], 1),
        (["S.L"], 2),
        (["S.L"], 1),
        (["SRL"], 1),
        (["LS", "RL"], 1),
        (["LS", "RL"], 2),
        (["S.R.L"], 2),
        (["S.R.L"], 1),
        (["S", "L"], 1),
        (["SX", "XL"], 5),
        (["S..", "XX.", "L.."], 6),
        (["S..", "XX.", "L.."], 5),
        (["LSL"], 3),
        (["LSL"], 2),
        (["S."], 3),
        (["LRSRL"], 2),
    ]
    shown = [min_moves(grid, energy)
             for grid, energy in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for energy in range(1, 5):
        for a in range(9):
            for b in range(9):
                for c in range(9):
                    if (a == 4 or b == 4 or c == 4
                            or a == b or a == c
                            or b == c):
                        continue
                    grid = [["."] * 3
                            for _ in range(3)]
                    grid[1][1] = "S"
                    grid[a // 3][a % 3] = "L"
                    grid[b // 3][b % 3] = "X"
                    grid[c // 3][c % 3] = "R"
                    rows = ["".join(row)
                            for row in grid]
                    big = fold_check(
                        big, min_moves(rows, energy))
    print(f"big case: checksum {big}")
    rng = Lcg(3568)
    check = 0
    for _ in range(1000):
        grid, energy = random_case(rng)
        check = fold_check(
            check, min_moves(grid, energy))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
