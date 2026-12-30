#!/usr/bin/env python3
# LeetCode #3658: GCD of Odd and Even
# Sums -- Python mirror of the star
# arm. The smallest n positive odd
# numbers sum to n * n and the
# smallest n positive even numbers sum
# to n * (n + 1); the answer is the
# gcd of those two closed forms, taken
# with math.gcd, the mirror of Kara's
# i64.gcd. n < 1 answers -1. The
# output is byte-identical to the Kara
# arms.

import math


def gcd_of_odd_even_sums(n):
    if n < 1:
        return -1
    return math.gcd(n * n, n * (n + 1))


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    return 1 + (t * 37 + 11) % 100


def random_case(rng):
    return 1 + rng.next() % 50


def main():
    cases = [4, 5, 1, 2, 3, 6, 7, 10, 99,
             100, 500, 1000]
    print(" ".join(
        str(gcd_of_odd_even_sums(n))
        for n in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   gcd_of_odd_even_sums(
                       big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3658)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     gcd_of_odd_even_sums(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
