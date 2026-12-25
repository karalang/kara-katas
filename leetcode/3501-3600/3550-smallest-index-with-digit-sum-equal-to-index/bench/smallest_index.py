#!/usr/bin/env python3
# LeetCode #3550 bench -- Python: the
# star arm (enumerate, first index
# whose value's digit sum equals it,
# else -1) on 60000 arrays of length
# 100 generated in the loop from the
# LCG (seed 3550). Each case draws a
# kind first, then 100 values in
# 0..1000; a value in the first 28
# positions that would match its
# index is bumped by one (mod 1001),
# so the first 28 positions never
# match, and indices past 27 never
# can (digit sums are at most 27).
# When the kind draw is 0 mod 10 a
# 999 is planted at index 27, the
# latest possible match; the other
# nine cases in ten scan the whole
# array and answer -1. Generation is
# inside the timed region. The
# checksum folds in every answer as
# check = (check * 131 + got + 2) %
# 1000000007.


def digit_sum(x):
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total


def smallest_index(nums):
    return next(
        (i for i, x in enumerate(nums)
         if digit_sum(x) == i), -1)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3550
    check = 0
    for _case in range(60000):
        seed, draw = next_random(seed)
        kind = draw % 10
        nums = []
        for i in range(100):
            seed, draw = next_random(seed)
            v = draw % 1001
            if i < 28 and digit_sum(v) == i:
                v = (v + 1) % 1001
            nums.append(v)
        if kind == 0:
            nums[27] = 999
        got = smallest_index(nums)
        check = (check * 131 + got + 2) % 1000000007
    print(f"60000 cases: checksum {check}")


if __name__ == "__main__":
    main()
