#!/usr/bin/env python3
# Bench for LeetCode #3698: the star arm on
# 5000 cases generated in the loop. The LCG
# seeded 3698 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is a
# mountain array of length 2000: the peak sits
# in the middle third (chosen by a draw), the
# array rises by 3 plus a jitter bit per step
# to the peak and falls the same way after it,
# so exactly the two splits around the peak
# are valid and the answer is the smaller of
# their sum differences (answers run from 0 to
# 1997351). Each case runs the star arm: walk
# the rising run from the start and the
# falling run from the end to bound the valid
# left lengths, sum the array, and price the
# at most two candidates; generation is inside
# the timed region for every implementation.
# The sink folds each answer + 1 with
# fold(check, v) = (check * 131 + v) %
# 1000000007 and prints "5000 cases: checksum
# N".


def split_array(nums):
    n = len(nums)
    if n < 2:
        return -1
    left_max = 1
    while (left_max < n
           and nums[left_max - 1]
           < nums[left_max]):
        left_max += 1
    right_min = n - 1
    while (right_min > 0
           and nums[right_min - 1]
           > nums[right_min]):
        right_min -= 1
    lo = max(right_min, 1)
    hi = min(left_max, n - 1)
    if lo > hi:
        return -1
    total = sum(nums)
    pref = sum(nums[:lo])
    best = abs(total - 2 * pref)
    for length in range(lo + 1, hi + 1):
        pref += nums[length - 1]
        best = min(best, abs(total - 2 * pref))
    return best


def main():
    state = 3698
    check = 0
    for _case in range(5000):
        n = 2000
        state = (state * 1103515245
                 + 12345) % 2147483648
        peak = n // 3 + (state // 65536) % (n // 3)
        nums = []
        for i in range(n):
            state = (state * 1103515245
                     + 12345) % 2147483648
            jitter = (state // 65536) % 2
            if i < peak:
                nums.append((i + 1) * 3 + jitter)
            elif i > peak:
                nums.append((n - i) * 3 + jitter)
            else:
                nums.append(
                    3 * max(peak, n - peak)
                    + 10 + jitter)
        check = (check * 131
                 + split_array(nums) + 1) \
            % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
