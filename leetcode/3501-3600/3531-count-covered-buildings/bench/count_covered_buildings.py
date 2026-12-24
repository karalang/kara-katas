#!/usr/bin/env python3
# LeetCode #3531 bench -- Python: the
# star arm (row and column extents in
# arrays) on 40 cities of n = 1000 with
# 50000 buildings each. Buildings are
# placed by a coprime-step permutation of
# the 1000000 cells: cell (start + i *
# 99991) % 1000000 for i in 0..50000,
# with start drawn per city from the LCG
# (seed 3531); 99991 is coprime to
# 1000000, so the cells are distinct.
# Generation is inside the timed region.
# The checksum folds in each city's
# covered count.


def count_covered_buildings(n, buildings):
    row_min = [n + 1] * (n + 1)
    row_max = [0] * (n + 1)
    col_min = [n + 1] * (n + 1)
    col_max = [0] * (n + 1)
    for x, y in buildings:
        if y < row_min[x]:
            row_min[x] = y
        if y > row_max[x]:
            row_max[x] = y
        if x < col_min[y]:
            col_min[y] = x
        if x > col_max[y]:
            col_max[y] = x
    covered = 0
    for x, y in buildings:
        if (row_min[x] < y < row_max[x]
                and col_min[y] < x
                < col_max[y]):
            covered += 1
    return covered


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_answer(check, answer):
    return (check * 131 + answer + 1) % 1000000007


def main():
    seed = 3531
    check = 0
    for _city in range(40):
        seed, r = next_random(seed)
        start = r % 1000000
        buildings = []
        for i in range(50000):
            cell = (start + i * 99991) % 1000000
            buildings.append(
                [cell // 1000 + 1,
                 cell % 1000 + 1])
        check = fold_answer(
            check,
            count_covered_buildings(
                1000, buildings))
    print(f"40 cities: checksum {check}")


if __name__ == "__main__":
    main()
