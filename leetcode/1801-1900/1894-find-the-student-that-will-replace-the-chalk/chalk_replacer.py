#!/usr/bin/env python3
# LeetCode #1894: Find the Student that Will Replace the Chalk --
# Python mirror of the star arm: prefix sums, k modulo the round
# total, then bisect for the first prefix past the remainder.
from bisect import bisect_right
from itertools import accumulate


def chalk_replacer(chalk, k):
    prefix = list(accumulate(chalk))
    rem = k % prefix[-1]
    return bisect_right(prefix, rem)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536

def main():
    shown = [
        chalk_replacer([5, 1, 5], 22),
        chalk_replacer([3, 4, 1, 2], 25),
        chalk_replacer([1], 1),
        chalk_replacer([2, 3], 5),
        chalk_replacer([2, 3], 4),
        chalk_replacer([1, 2, 3], 7),
        chalk_replacer([4, 1], 9),
    ]
    print(" ".join(str(k) for k in shown))
    seed = 1894
    big = []
    for _ in range(100000):
        seed, r = next_random(seed)
        big.append(1 + r % 5)
    print(f"100000 students, k=10000000: {chalk_replacer(big, 10000000)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        chalk = []
        for _ in range(n):
            seed, r = next_random(seed)
            chalk.append(1 + r % 9)
        seed, r = next_random(seed)
        k = 1 + r % 200
        got = chalk_replacer(chalk, k)
        total += got
        check = (check * 131 + got + 1) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
