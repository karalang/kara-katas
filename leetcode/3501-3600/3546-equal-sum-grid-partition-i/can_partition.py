#!/usr/bin/env python3
# LeetCode #3546: Equal Sum Grid
# Partition I -- Python mirror of the
# star arm: total plus running prefixes.
# An odd total answers False at once;
# otherwise walk a running prefix down
# the rows (stopping before the last row,
# so the bottom section stays non-empty)
# and then across the columns, answering
# True the moment a prefix equals half
# the total. Entries are positive, so
# each prefix only grows and a walk can
# stop once it passes half. Output is
# byte-identical to the Kara arms.


def can_partition(grid):
    m = len(grid)
    n = len(grid[0])
    total = 0
    for i in range(m):
        for j in range(n):
            total += grid[i][j]
    if total % 2 == 1:
        return False
    half = total // 2
    prefix = 0
    for i in range(m - 1):
        for j in range(n):
            prefix += grid[i][j]
        if prefix == half:
            return True
        if prefix > half:
            break
    prefix = 0
    for j in range(n - 1):
        for i in range(m):
            prefix += grid[i][j]
        if prefix == half:
            return True
        if prefix > half:
            break
    return False


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    m = 1 + draw % 6
    seed, draw = next_random(seed)
    n = 1 + draw % 6
    grid = []
    for _i in range(m):
        row = []
        for _j in range(n):
            seed, draw = next_random(seed)
            row.append(1 + draw % 3)
        grid.append(row)
    return seed, grid


def big_grid(seed, planted):
    drawn = 15 if planted else 30
    grid = []
    for _i in range(drawn):
        row = []
        for _j in range(40):
            seed, draw = next_random(seed)
            row.append(1 + draw % 9)
        grid.append(row)
    if planted:
        for i in range(15):
            grid.append(list(grid[14 - i]))
    return seed, grid


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def main():
    cases = [
        [[1, 4], [2, 3]],
        [[1, 3], [2, 4]],
        [[1, 2, 3]],
        [[1, 2, 4]],
        [[2], [2]],
        [[1], [2], [3]],
        [[1], [1], [1]],
        [[5]],
        [[1, 1], [1, 1]],
        [[2, 1], [1, 1]],
        [[1, 2], [4, 3]],
        [[1, 2], [3, 4]],
        [[3, 1], [1, 3]],
        [[10, 20], [30, 40]],
        [[100000, 100000]],
        [[100000], [99999]],
        [[1, 2, 3, 4]],
        [[5, 5, 5, 5]],
        [[2, 2], [3, 3], [5, 5]],
        [[1, 1, 1], [1, 1, 1], [1, 1, 1],
         [1, 1, 1]],
    ]
    shown = [1 if can_partition(g) else 0
             for g in cases]
    print(" ".join(str(x) for x in shown))
    seed = 1234567
    big = 0
    for idx in range(40):
        seed, grid = big_grid(seed, idx % 5 == 4)
        big = fold_check(big, can_partition(grid))
    print(f"big case: checksum {big}")
    seed = 3546
    check = 0
    for _case in range(1000):
        seed, grid = random_case(seed)
        check = fold_check(
            check, can_partition(grid))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
