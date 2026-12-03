# LeetCode #3276 -- Python mirror of score.kara: over the values, with
# the rows used as a mask, best[m] the largest score using exactly the
# rows in m.


def max_score(grid):
    rows = len(grid)
    most = max(max(row) for row in grid)
    holders = [0] * (most + 1)
    for r, row in enumerate(grid):
        for v in row:
            holders[v] |= 1 << r
    full = 1 << rows
    best = [-1] * full
    best[0] = 0
    for v in range(1, most + 1):
        if holders[v] == 0:
            continue
        before = list(best)
        for mask in range(full):
            if before[mask] < 0:
                continue
            for r in range(rows):
                if holders[v] >> r & 1 == 1 and mask >> r & 1 == 0:
                    nxt = mask | 1 << r
                    best[nxt] = max(best[nxt], before[mask] + v)
    return max(best)


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def grid_of(rows, cols, most, seed):
    return [[1 + next_random(seed) % most for _ in range(cols)] for _ in range(rows)]


def main():
    cases = [
        [[1, 2, 3], [4, 3, 2], [1, 1, 1]],
        [[8, 7, 6], [8, 3, 2]],
        [[5, 5], [5, 5]],
        [[9, 8], [9, 1], [9, 2]],
        [[3], [3], [4]],
    ]
    print("[" + ", ".join(str(max_score(g)) for g in cases) + "]")
    seed = [3276]
    wide = grid_of(10, 10, 100, seed)
    tight = grid_of(10, 10, 12, seed)
    top = [[v + 90 for v in row] for row in grid_of(10, 10, 10, seed)]
    print(f"{max_score(wide)} {max_score(tight)} {max_score(top)}")
    total = 0
    check = 0
    for _ in range(2000):
        rows = 1 + next_random(seed) % 6
        cols = 1 + next_random(seed) % 6
        score = max_score(grid_of(rows, cols, 10, seed))
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"2000 random grids: score sum {total}, checksum {check}")


main()
