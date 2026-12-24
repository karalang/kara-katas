#!/usr/bin/env python3
# LeetCode #3502 bench -- Python: the star arm
# (itertools.accumulate with min, the running
# minimum) on 20000 random cost arrays of length
# 100 (the constraint maximum) with values in
# 1..=100 from the LCG (seed 3502). Generation is
# inside the timed region. The checksum folds in
# every answer element.
from itertools import accumulate


def min_cost(cost):
    return list(accumulate(cost, min))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3502
    check = 0
    for _case in range(20000):
        cost = []
        for _i in range(100):
            seed, r = next_random(seed)
            cost.append(1 + r % 100)
        for x in min_cost(cost):
            check = (check * 131 + x) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
