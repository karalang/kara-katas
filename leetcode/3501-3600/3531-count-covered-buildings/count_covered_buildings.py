#!/usr/bin/env python3
# LeetCode #3531: Count Covered
# Buildings -- Python mirror of the star
# arm: row and column extents in arrays.
# A building at (x, y) is covered exactly
# when its row x holds a building with a
# smaller y and one with a larger y, and
# its column y holds a building with a
# smaller x and one with a larger x.
# Only the extremes of each row and
# column matter, so one pass records the
# smallest and largest coordinate seen
# per row and per column (sentinels n + 1
# and 0 for empty rows and columns), and
# a second pass counts the buildings
# strictly inside both extents. The
# out-of-constraint empty building list
# answers 0.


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


def has_building(buildings, x, y):
    for b in buildings:
        if b[0] == x and b[1] == y:
            return True
    return False


def make_city(seed, n, k):
    buildings = []
    while len(buildings) < k:
        seed, r = next_random(seed)
        x = 1 + r % n
        seed, r = next_random(seed)
        y = 1 + r % n
        if not has_building(buildings, x, y):
            buildings.append([x, y])
    return seed, buildings


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 7
    seed, r = next_random(seed)
    k = 1 + r % (n * n)
    seed, buildings = make_city(seed, n, k)
    return seed, n, buildings


def fold_answer(check, answer):
    return (check * 131 + answer + 1) % 1000000007


def main():
    ns = [3, 3, 5, 1, 3, 3, 4, 6, 5, 5, 3,
          10, 3, 3]
    cases = [
        [[1, 2], [2, 2], [3, 2], [2, 1],
         [2, 3]],
        [[1, 1], [1, 2], [2, 1], [2, 2]],
        [[1, 3], [3, 2], [3, 3], [3, 5],
         [5, 3]],
        [[1, 1]],
        [[2, 2]],
        [[1, 1], [1, 2], [1, 3], [2, 1],
         [2, 2], [2, 3], [3, 1], [3, 2],
         [3, 3]],
        [[1, 2], [3, 2], [2, 1], [2, 3],
         [2, 2], [4, 4]],
        [[2, 2], [2, 3], [2, 4], [2, 5],
         [3, 2], [3, 3], [3, 4], [3, 5],
         [4, 2], [4, 3], [4, 4], [4, 5],
         [5, 2], [5, 3], [5, 4], [5, 5]],
        [[3, 1], [3, 2], [3, 3], [3, 4],
         [3, 5]],
        [[1, 3], [2, 3], [3, 3], [4, 3],
         [5, 3]],
        [[2, 2], [1, 2], [2, 1], [2, 3]],
        [[5, 5], [5, 1], [5, 10], [1, 5],
         [10, 5]],
        [],
        [[1, 2], [1, 1], [1, 3], [2, 2],
         [3, 2]],
    ]
    shown = []
    for i in range(len(cases)):
        shown.append(str(count_covered_buildings(
            ns[i], cases[i])))
    print(" ".join(shown))
    # The big case: 10 cities of n = 50
    # with 1000 distinct buildings each,
    # drawn by rejection from the LCG
    # (seed 1234567), every answer folded
    # into the checksum.
    seed = 1234567
    check = 0
    for _city in range(10):
        seed, buildings = make_city(
            seed, 50, 1000)
        check = fold_answer(
            check,
            count_covered_buildings(
                50, buildings))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed
    # 3531), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3531
    check = 0
    for _case in range(1000):
        seed, n, buildings = random_case(seed)
        check = fold_answer(
            check,
            count_covered_buildings(
                n, buildings))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
