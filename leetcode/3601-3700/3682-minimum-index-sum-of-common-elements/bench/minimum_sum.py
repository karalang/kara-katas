#!/usr/bin/env python3
# Bench for LeetCode #3682: the star arm on
# 20 cases generated in the loop. Each case
# is two arrays of 100000 -- the length
# ceiling -- drawn from the 20001 values
# -10000..10000 by the LCG seeded 3682,
# state = (state * 1103515245 + 12345) %
# 2147483648, continuing across cases and
# across the two arrays, one step per
# element giving (state // 65536) % 20001 -
# 10000. About 19900 distinct values land
# in nums2's first-index dict and nearly
# every nums1 element finds its value
# there, so both the dict build and the
# lookup scan run hot; the answers land
# between 38 and 299. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans + 1)
# % 1000000007 and prints "20 cases:
# checksum N".


MOD = 1000000007


def minimum_sum(nums1, nums2):
    first = {}
    for j, x in enumerate(nums2):
        if x not in first:
            first[x] = j
    best = None
    for i, x in enumerate(nums1):
        if x in first:
            cand = i + first[x]
            best = cand if best is None \
                else min(best, cand)
    return -1 if best is None else best


def main():
    state = 3682
    check = 0
    for _case in range(20):
        nums1 = []
        nums2 = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums1.append((state // 65536)
                         % 20001 - 10000)
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums2.append((state // 65536)
                         % 20001 - 10000)
        ans = minimum_sum(nums1, nums2)
        check = (check * 131 + ans + 1) % MOD
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
