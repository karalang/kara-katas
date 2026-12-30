#!/usr/bin/env python3
# Bench for LeetCode #3688: the star arm on
# 20000 cases generated in the loop. The LCG
# seeded 3688 -- state = (state * 1103515245 +
# 12345) % 2147483648 -- continues across cases,
# and each case is 100 elements (the constraint
# ceiling), each element state % 100 + 1 after
# one LCG step, so values span 1..100. Each case
# ORs its even elements together (filter, then
# reduce from 0) and the answer x folds into the
# sink as check = (check * 131 + x) % 1000000007.
# Generation is inside the timed region for every
# implementation. Prints "20000 cases: checksum
# N".
#

from functools import reduce


def main():
    state = 3688
    check = 0
    for _case in range(20000):
        nums = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 100 + 1)
        ans = reduce(
            lambda acc, x: acc | x,
            filter(lambda x: x % 2 == 0, nums),
            0)
        check = (check * 131 + ans) % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
