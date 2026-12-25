#!/usr/bin/env python3
# LeetCode #3596: Minimum Cost Path with
# Alternating Directions I -- Python mirror
# of the star arm. Track s = i + j: the
# start (0, 0) has s = 0, an odd move
# (right or down) raises s by one, and the
# following even move (left or up) lowers
# it by one, so the walk only ever occupies
# cells with s in {0, 1}. The destination
# has s = m + n - 2, reachable only when
# that is 0 (1x1, cost 1) or 1 (2x1 and
# 1x2, cost 1 + m * n = 3); every other
# size answers -1. Sizes below the
# constraint floor answer -1. The output
# is byte-identical to the Kara arms.


def min_cost(m, n):
    if m < 1 or n < 1:
        return -1
    s = m + n - 2
    if s == 0:
        return 1
    if s == 1:
        return 1 + m * n
    return -1


def fold(check, ans):
    return (check * 131 + ans + 2) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    cases = [
        [1, 1], [2, 1], [1, 2], [2, 2],
        [1, 3], [3, 1], [3, 3], [2, 3],
        [3, 2], [1, 6], [6, 1], [6, 6],
        [0, 1], [1, 0], [0, 0], [-1, 2],
    ]
    print(" ".join(str(min_cost(m, n))
                   for m, n in cases))
    big = 0
    for m in range(1, 21):
        for n in range(1, 21):
            big = fold(big, min_cost(m, n))
    print(f"big case: checksum {big}")
    rng = Lcg(3596)
    check = 0
    for _ in range(1000):
        m = 1 + rng.next() % 4
        n = 1 + rng.next() % 4
        check = fold(check, min_cost(m, n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
