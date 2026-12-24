#!/usr/bin/env python3
# LeetCode #3502: Minimum Cost to Reach Every
# Position -- Python mirror of the star arm:
# itertools.accumulate with min carries the
# running minimum, one answer per position.
from itertools import accumulate


def min_cost(cost):
    return list(accumulate(cost, min))


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def fold_vec(check, ans):
    for x in ans:
        check = fold_check(check, x)
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_cost(seed, n):
    cost = []
    for _i in range(n):
        seed, r = next_random(seed)
        cost.append(1 + r % 100)
    return seed, cost


def main():
    cases = [
        [5, 3, 4, 1, 3, 2],
        [1, 2, 4, 6, 7],
        [],
        [1],
        [100],
        [100, 1],
        [1, 100],
        [3, 3, 3],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4],
        [2, 1, 2, 1],
        [10, 9, 11, 8, 12],
        [7, 7, 6, 6, 5],
        [100, 99, 100, 99],
    ]
    shown = []
    for cost in cases:
        shown.extend(min_cost(cost))
    print(" ".join(str(x) for x in shown))
    # the big line: a cost array of length 100
    # (the constraint maximum) with values in
    # 1..=100 from the LCG (seed 1234567). The
    # checksum folds in every answer element.
    seed, big = random_cost(1234567, 100)
    print(f"big case: checksum {fold_vec(0, min_cost(big))}")
    # 1000 random cases from the LCG (seed 3502),
    # within the constraints: length in 1..=20
    # drawn first, then costs in 1..=100.
    seed = 3502
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        seed, cost = random_cost(seed, n)
        check = fold_vec(check, min_cost(cost))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
