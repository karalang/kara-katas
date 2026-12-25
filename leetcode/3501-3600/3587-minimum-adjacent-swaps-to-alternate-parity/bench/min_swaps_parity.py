#!/usr/bin/env python3
# Bench for LeetCode #3587: the star arm on 20
# cases of n = 100000 (the constraint
# ceiling), generated in the loop from the LCG
# (seed 3587, continuing across cases). Each
# case is a uniformly shuffled balanced parity
# sequence -- exactly 50000 evens and 50000
# odds, so both alternating patterns are
# feasible and the displacement sums are large
# (answers around 10^7) -- built by drawing a
# parity per position and forcing the other
# parity once one side runs out. Values are
# distinct: evens are 2, 4, 6, ... and odds
# 1, 3, 5, ... in order of appearance.
# Generation is inside the timed region for
# every implementation. The sink folds every
# answer as check = (check * 131 + (got + 1) %
# 1000000007) % 1000000007 and prints "20
# cases: checksum N".


def min_swaps_parity(nums):
    n = len(nums)
    k = 0
    sum_even_first = 0
    sum_odd_first = 0
    for i, x in enumerate(nums):
        if x % 2 == 0:
            sum_even_first += abs(i - 2 * k)
            sum_odd_first += abs(i - (2 * k + 1))
            k += 1
    ans = -1
    if k == (n + 1) // 2:
        ans = sum_even_first
    if k == n // 2:
        if ans == -1 or sum_odd_first < ans:
            ans = sum_odd_first
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3587)
    check = 0
    for _ in range(20):
        nums = []
        evens_left = 50000
        odds_left = 50000
        ev = 0
        od = 0
        for _i in range(100000):
            r = rng.next()
            take_even = r % 2 == 0
            if evens_left == 0:
                take_even = False
            if odds_left == 0:
                take_even = True
            if take_even:
                ev += 1
                nums.append(2 * ev)
                evens_left -= 1
            else:
                od += 1
                nums.append(2 * od - 1)
                odds_left -= 1
        got = min_swaps_parity(nums)
        check = (check * 131 + (got + 1) % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
