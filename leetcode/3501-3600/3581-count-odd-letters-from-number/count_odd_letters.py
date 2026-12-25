#!/usr/bin/env python3
# LeetCode #3581: Count Odd Letters From
# Number -- Python mirror of the star arm:
# peel digits off the right, toggle one
# parity bit per spelled letter, and count
# the set bits. XOR is commutative, so
# peeling in reverse digit order toggles
# the same bits as spelling left to right.
# The output is byte-identical to the Kara
# arms.


WORDS = [
    "zero", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine",
]


def count_odd_letters(n):
    mask = 0
    x = n
    while True:
        for c in WORDS[x % 10]:
            mask ^= 1 << (ord(c) - 97)
        x //= 10
        if x == 0:
            break
    return bin(mask).count("1")


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    hi = rng.next()
    lo = rng.next()
    return 1 + (hi * 32768 + lo) % 1000000000


def main():
    cases = [
        41, 20, 1, 8, 9, 10, 11, 22, 100,
        101, 478, 2024, 123456789, 987654321,
        999999999, 1000000000, 500,
    ]
    shown = [count_odd_letters(n) for n in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for n in range(1, 20001):
        big = fold_check(big, count_odd_letters(n))
    print(f"big case: checksum {big}")
    rng = Lcg(3581)
    check = 0
    for _ in range(1000):
        check = fold_check(
            check, count_odd_letters(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
