#!/usr/bin/env python3
# Bench for LeetCode #3581: the star arm on
# 500000 values generated in the loop from
# the LCG (seed 3581, continuing across
# values): each n is 1 + (hi * 32768 + lo)
# % 1000000000 from two draws, covering
# 1..=10^9. Generation is inside the timed
# region for every implementation. The sink
# folds every answer as check = (check *
# 131 + got % 1000000007) % 1000000007 and
# prints "500000 values: checksum N".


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


def main():
    seed = 3581
    check = 0
    for _i in range(500000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        hi = seed // 65536
        seed = (seed * 1103515245 + 12345) % 2147483648
        lo = seed // 65536
        n = 1 + (hi * 32768 + lo) % 1000000000
        got = count_odd_letters(n)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"500000 values: checksum {check}")


if __name__ == "__main__":
    main()
