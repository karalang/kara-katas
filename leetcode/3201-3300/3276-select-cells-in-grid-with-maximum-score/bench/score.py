# LeetCode #3276 -- the bench, in Python, the same as score.kara: over the values, with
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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 grids of 10 by 10, the constraints' most, values from 1 to 100,
    # all drawn before any is answered
    seed = [3276]
    grids = []
    for _ in range(100):
        grids.append([[1 + next_random(seed) % 100 for _ in range(10)] for _ in range(10)])
    total = 0
    check = 0
    for grid in grids:
        score = max_score(grid)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"100 grids of 10 by 10: score sum {total}, checksum {check}")


main()
