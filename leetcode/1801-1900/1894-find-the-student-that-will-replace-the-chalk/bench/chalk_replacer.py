#!/usr/bin/env python3
# LeetCode #1894 bench -- Python: the star arm (prefix sums by
# accumulate, k modulo the round total, bisect) on 50 rounds of
# 100000 students needing 1 to 100 chalk from the LCG, k = 1000000000.
from bisect import bisect_right
from itertools import accumulate


def chalk_replacer(chalk, k):
    prefix = list(accumulate(chalk))
    rem = k % prefix[-1]
    return bisect_right(prefix, rem)


def main():
    seed = 1894
    check = 0
    for _ in range(50):
        chalk = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chalk.append(1 + (seed // 65536) % 100)
        got = chalk_replacer(chalk, 1000000000)
        check = (check * 131 + got + 1) % 1000000007
    print(f"50 rounds of 100000 students: checksum {check}")


if __name__ == "__main__":
    main()
