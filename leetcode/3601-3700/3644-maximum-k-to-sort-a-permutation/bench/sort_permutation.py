#!/usr/bin/env python3
# Bench for LeetCode #3644: the star arm on
# 20 queries, each at the constraint ceiling
# of n = 100000, generated in the loop from
# the LCG seeded 3644 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536 -- continuing across queries.
# Each query first draws an aligned segment
# start lo = (draw % 12) * 8192, fills the
# identity permutation 0..99999, then
# Fisher-Yates shuffles only the segment
# lo..lo + 8191 (for i from 8191 down to 1,
# swap position lo + i with lo + j for j
# uniform in 0..i), so the permutation is
# sorted outside one aligned 8192 block and
# the misplaced values all share the block's
# high bits: the answer is lo itself on
# every query here, varying from 0 to 90112,
# rather than the 0 a full shuffle of
# 0..99999 would almost surely give. The
# star arm still scans all 100000 positions
# and folds roughly 8192 misplaced values
# per query. Generation is inside the timed
# region for every implementation. The sink
# folds every answer as check = (check * 131
# + ans) % 1000000007 and prints "20 cases:
# checksum N".
#


def sort_permutation(nums):
    ans = 0
    found = False
    for i in range(len(nums)):
        if nums[i] != i:
            if found:
                ans = ans & nums[i]
            else:
                ans = nums[i]
                found = True
    return ans if found else 0


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3644)
    check = 0
    for _q in range(20):
        lo = (rng.next() % 12) * 8192
        nums = list(range(100000))
        i = 8191
        while i > 0:
            j = rng.next() % (i + 1)
            nums[lo + i], nums[lo + j] = \
                nums[lo + j], nums[lo + i]
            i -= 1
        got = sort_permutation(nums)
        check = (check * 131 + got) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
