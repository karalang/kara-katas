#!/usr/bin/env python3
# Bench for LeetCode #3634: the star arm
# on 10 queries, each at the constraint
# ceiling of n = 100000 values,
# generated in the loop from the LCG
# seeded 3634 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536 -- continuing across
# queries. Each query draws k = 1 + draw
# % 10 first, then the 100000 values,
# each from two draws as 1 + (hi * 32768
# + lo) % 1000000000, so values spread
# over the whole 1..1000000000
# constraint range. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + got)
# % 1000000007 and prints "10 cases:
# checksum N".
#
#


def min_removal(nums, k):
    if len(nums) == 0:
        return 0
    ordered = sorted(nums)
    n = len(ordered)
    best = 0
    j = 0
    for i in range(n):
        if j < i:
            j = i
        while j < n and ordered[j] <= k * ordered[i]:
            j += 1
        if j - i > best:
            best = j - i
    return n - best



class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3634)
    check = 0
    for _q in range(10):
        k = 1 + rng.next() % 10
        nums = []
        for _i in range(100000):
            hi = rng.next()
            lo = rng.next()
            nums.append(
                1 + (hi * 32768 + lo)
                % 1000000000)
        check = (check * 131
                 + min_removal(nums, k)
                 ) % 1000000007
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
