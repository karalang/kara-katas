#!/usr/bin/env python3
# LeetCode #3666: Minimum Operations
# to Equalize Binary String -- Python
# mirror of the star arm. Only the
# zero count z matters: trying the
# operation count i from 1 up, the
# i * k flips must split so the z
# initial zeros get an odd number of
# flips each (at least 1, at most the
# zero capacity i or i - 1 by parity)
# and the initial ones an even number
# each (at most the one capacity).
# The first i whose parity matches
# and whose capacity interval for the
# flips landing on initial zeros is
# nonempty is the answer; trying i up
# to n is enough. A string with no
# '0' answers 0 even at an invalid k;
# otherwise k <= 0 or k > n answers
# -1. The output is byte-identical
# to the Kara arms.


def min_operations(s, k):
    n = len(s)
    z = s.count("0")
    if z == 0:
        return 0
    if k <= 0 or k > n:
        return -1
    for i in range(1, n + 1):
        if (i * k - z) % 2 != 0:
            continue
        cap_zero = i if i % 2 == 1 else i - 1
        cap_one = i if i % 2 == 0 else i - 1
        lo = max(z, i * k - (n - z) * cap_one)
        hi = min(z * cap_zero, i * k)
        if (lo - z) % 2 != 0:
            lo += 1
        if lo <= hi:
            return i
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


def big_case(t):
    zeros = (1000, 0, 500, 1)[t % 4]
    return "0" * zeros + "1" * (1000 - zeros), 1000


def random_case(rng):
    n = 1 + rng.next() % 7
    k = 1 + rng.next() % n
    s = "".join("0" if rng.next() % 2 == 0 else "1"
                for _ in range(n))
    return s, k


def main():
    cases = [
        ("110", 1),
        ("0101", 3),
        ("101", 2),
        ("1", 1),
        ("0", 1),
        ("00", 1),
        ("00", 2),
        ("01", 1),
        ("01", 2),
        ("001", 2),
        ("001", 3),
        ("000", 2),
        ("0000", 3),
        ("0000", 2),
        ("010", 1),
        ("1000", 2),
        ("111", 2),
        ("1010", 3),
        ("00000", 4),
        ("1100", 3),
        ("111000", 4),
        ("000000", 5),
        ("100000", 5),
        ("1111110", 6),
        ("010101", 3),
        ("00000", 2),
        ("0011", 2),
    ]
    print(" ".join(str(min_operations(s, k))
                   for s, k in cases))
    big = 0
    for t in range(200):
        s, k = big_case(t)
        big = fold(big, min_operations(s, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3666)
    check = 0
    for _ in range(1000):
        s, k = random_case(rng)
        check = fold(check, min_operations(s, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
