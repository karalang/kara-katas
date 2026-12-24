#!/usr/bin/env python3
# LeetCode #3471 bench -- Python: the star arm (k = 1
# largest occurring once via a dict, k = n the
# maximum, otherwise the larger unique endpoint) on
# 100 random arrays of n = 100000 from the LCG, values
# in 0..50, scaled far beyond the n <= 50 constraint
# so the work is measurable. k cycles 1, n, n / 2 by
# case index so all three branches run; at this n and
# value range every value repeats, so the k = 1 and
# middle answers saturate at -1 and k = n at 50, but
# each branch still scans the whole array. The
# checksum folds in each answer + 1.


def largest_integer(nums, k):
    n = len(nums)
    if k == 1:
        counts = {}
        for x in nums:
            counts[x] = counts.get(x, 0) + 1
        ans = -1
        for x, c in counts.items():
            if c == 1:
                ans = max(ans, x)
        return ans
    if k == n:
        return max(nums) if nums else -1
    def endpoint(i):
        return nums[i] if nums.count(nums[i]) == 1 else -1
    return max(endpoint(0), endpoint(n - 1))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3471
    check = 0
    for c in range(100):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(r % 51)
        k = 1 if c % 3 == 0 else 100000 if c % 3 == 1 else 50000
        check = (check * 131 + largest_integer(nums, k) + 1) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
