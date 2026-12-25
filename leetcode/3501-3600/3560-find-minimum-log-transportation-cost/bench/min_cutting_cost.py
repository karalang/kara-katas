#!/usr/bin/env python3
# LeetCode #3560 bench -- Python: the
# star arm (the closed form
# k * (x - k) on the longer log x when
# x > k, else 0) on 5000000 valid
# triples generated in the loop from
# the LCG (seed 3560): k uniform in
# 2..100000, then one mode in three --
# both logs at most k, the first log
# in k + 1..2k with the second at most
# k, or the mirror image -- so every
# triple is transportable. Generation
# is inside the timed region; the star
# arm itself is O(1), so the loop is
# mostly LCG and checksum work. The
# checksum folds in every answer as
# check = (check * 131 + got %
# 1000000007 + 1) % 1000000007.


def min_cutting_cost(n, m, k):
    x = max(n, m)
    if x <= k:
        return 0
    return k * (x - k)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3560
    check = 0
    for _case in range(5000000):
        seed, draw = next_random(seed)
        k = 2 + draw % 99999
        seed, draw = next_random(seed)
        mode = draw % 3
        if mode == 0:
            seed, draw = next_random(seed)
            n = 1 + draw % k
            seed, draw = next_random(seed)
            m = 1 + draw % k
        elif mode == 1:
            seed, draw = next_random(seed)
            n = k + 1 + draw % k
            seed, draw = next_random(seed)
            m = 1 + draw % k
        else:
            seed, draw = next_random(seed)
            n = 1 + draw % k
            seed, draw = next_random(seed)
            m = k + 1 + draw % k
        got = min_cutting_cost(n, m, k)
        check = (check * 131
            + got % 1000000007 + 1) % 1000000007
    print(f"5000000 cases: checksum {check}")


if __name__ == "__main__":
    main()
