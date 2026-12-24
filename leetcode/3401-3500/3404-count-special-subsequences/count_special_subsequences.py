#!/usr/bin/env python3
# LeetCode #3404: Count Special Subsequences -- Python
# mirror of the star arm: sweep r, keeping a dict from
# each reduced ratio nums[p] / nums[q] (q <= r - 2) to its
# left-pair count; every s >= r + 2 then contributes the
# stored count of nums[s] / nums[r].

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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, m):
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % m)
    return seed, nums


def main():
    shown = [
        number_of_subsequences([1, 2, 3, 4, 3, 6, 1]),
        number_of_subsequences([3, 4, 3, 4, 3, 4, 3, 4]),
        number_of_subsequences([]),
        number_of_subsequences([5]),
        number_of_subsequences([1, 1, 1, 1, 1, 1]),
        number_of_subsequences([1, 1, 1, 1, 1, 1, 1]),
        number_of_subsequences([1, 1, 1, 1, 1, 1, 1, 1]),
        number_of_subsequences([2, 9, 3, 9, 6, 9, 4]),
        number_of_subsequences([1, 2, 1, 2, 1, 2, 1]),
        number_of_subsequences([3, 4, 3, 4, 3, 4, 3, 4, 3]),
        number_of_subsequences([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
        number_of_subsequences([1, 2, 3, 4, 5, 6, 7]),
        number_of_subsequences([6, 9, 2, 9, 3, 9, 9]),
        number_of_subsequences([1000, 1, 500, 1, 2, 1, 1]),
        number_of_subsequences([4, 4, 4, 4, 4, 4, 4, 4]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 60 copies of 7; every spaced quadruple
    # counts, C(57, 4) = 395010.
    big = [7] * 60
    print(f"big case: {number_of_subsequences(big)}")
    # 2000 random cases: length 1..14, values from 1..=m
    # for m in 1..6.
    seed = 3404
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 14
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, number_of_subsequences(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
