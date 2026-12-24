#!/usr/bin/env python3
# LeetCode #3404 bench -- Python: the star arm (sweep r,
# dict from reduced ratio nums[p] / nums[q] to left-pair
# counts, probe with nums[s] / nums[r]) on 10 random
# arrays from the LCG: length 1000, values in 1..10, so
# reduced ratios repeat constantly and most probes hit.
# The checksum folds in each answer. Generation is inside
# the timed region for every implementation.

from math import gcd


def number_of_subsequences(nums):
    n = len(nums)
    ratios = {}
    ans = 0
    for r in range(n):
        q = r - 2
        if q >= 2:
            for p in range(q - 1):
                g = gcd(nums[p], nums[q])
                key = (nums[p] // g, nums[q] // g)
                ratios[key] = ratios.get(key, 0) + 1
        for s in range(r + 2, n):
            g = gcd(nums[s], nums[r])
            ans += ratios.get((nums[s] // g, nums[r] // g), 0)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3404
    check = 0
    for _ in range(10):
        nums = []
        for _i in range(1000):
            seed, r = next_random(seed)
            nums.append(1 + r % 10)
        check = (check * 131 + number_of_subsequences(nums)) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
