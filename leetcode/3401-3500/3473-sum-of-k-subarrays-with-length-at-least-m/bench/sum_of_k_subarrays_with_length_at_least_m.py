#!/usr/bin/env python3
# LeetCode #3473 bench -- Python: the star arm
# (rolling DP over prefix sums, one layer per
# subarray, a running maximum of prev[p] - prefix[p])
# on 10 random arrays of n = 20000 from the LCG,
# values in -10..10, scaled beyond the n <= 2000
# constraint so the work is measurable, with k = 10
# and m cycling 1, 2, 3 by case index. The checksum
# folds in each answer, negative answers folded back
# into range.


def max_sum(nums, k, m):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    neg = -1000000000000000
    prev = [0] * (n + 1)
    for _t in range(1, k + 1):
        cur = [neg] * (n + 1)
        best = neg
        for i in range(n + 1):
            if i >= m and prev[i - m] > neg // 2:
                best = max(best, prev[i - m] - prefix[i - m])
            if best > neg // 2:
                cur[i] = prefix[i] + best
            if i > 0:
                cur[i] = max(cur[i], cur[i - 1])
        prev = cur
    return prev[n]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3473
    check = 0
    for c in range(10):
        nums = []
        for _i in range(20000):
            seed, r = next_random(seed)
            nums.append(r % 21 - 10)
        got = max_sum(nums, 10, 1 + c % 3)
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
