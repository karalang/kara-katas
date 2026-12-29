#!/usr/bin/env python3
# Bench for LeetCode #3641: the star arm on 20
# queries, each at the constraint ceiling of n
# = 100000, generated in the loop from the LCG
# seeded 3641 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continuing across queries. Each query first
# draws k uniform in 20..69, then 100000
# values uniform in 1..20000, inside the
# constraint range. With about fifty repeating
# values allowed over a 20000-value pool the
# longest window is roughly 1200..2000 long,
# so the left edge advances through almost the
# whole array and both map updates and the
# shrink loop do real work on every query.
# Generation is inside the timed region for
# every implementation. The sink folds every
# answer as check = (check * 131 + ans) %
# 1000000007 and prints "20 cases: checksum
# N".
#


def longest_subarray(nums, k):
    counts = {}
    left = 0
    repeating = 0
    ans = 0
    for right in range(len(nums)):
        c = counts.get(nums[right], 0) + 1
        counts[nums[right]] = c
        if c == 2:
            repeating += 1
        while repeating > k:
            lc = counts.get(nums[left], 0)
            if lc == 2:
                repeating -= 1
            counts[nums[left]] = lc - 1
            left += 1
        if right - left + 1 > ans:
            ans = right - left + 1
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3641)
    check = 0
    for _q in range(20):
        k = 20 + rng.next() % 50
        nums = []
        for _i in range(100000):
            nums.append(1 + rng.next() % 20000)
        got = longest_subarray(nums, k)
        check = (check * 131 + got) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
