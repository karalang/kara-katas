#!/usr/bin/env python3
# LeetCode #3428: Maximum and Minimum Sums of at
# Most Size K Subsequences -- Python mirror of the
# star arm: sort, then each element contributes
# a[i] * (F[i] + F[n-1-i]) where F[m] is the number
# of ways to pick fewer than k other elements from
# m, sum_{t<k} C(m, t). Python spells the counts
# with math.comb, which Kara does not have (the
# Kara arm advances a truncated Pascal row
# instead); the counting is the same. Extensions
# match: empty array and k <= 0 answer 0, k > n is
# capped at n, negatives reduce mod 1e9+7.

from math import comb

MOD = 1000000007


def min_max_sums(nums, k):
    n = len(nums)
    if k <= 0 or n == 0:
        return 0
    kk = min(k, n)
    a = sorted(nums)
    f = [sum(comb(m, t) for t in range(kk)) % MOD for m in range(n)]
    return sum((x % MOD) * (f[i] + f[n - 1 - i]) for i, x in enumerate(a)) % MOD


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_max_sums([1, 2, 3], 2),
        min_max_sums([5, 0, 6], 1),
        min_max_sums([1, 1, 1], 2),
        min_max_sums([], 1),
        min_max_sums([7], 1),
        min_max_sums([0], 1),
        min_max_sums([2, 4], 2),
        min_max_sums([4, 1], 2),
        min_max_sums([1, 2, 3], 3),
        min_max_sums([1, 2, 3], 1),
        min_max_sums([10, 20, 30, 40], 2),
        min_max_sums([3, 3, 3, 3], 2),
        min_max_sums([-1, 2], 2),
        min_max_sums([1000000000, 1000000000], 2),
        min_max_sums([1, 2, 3], 5),
        min_max_sums([1, 2, 3], 0),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 24 values up to 10^9, k = 12.
    big = [(i * i) % 997 * 1000000 + (i * 12345) % 1000000 for i in range(24)]
    print(f"big case: {min_max_sums(big, 12)}")
    # 2000 random cases: n in 1..12, k in 1..n,
    # values in 0..100.
    seed = 3428
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        k = 1 + r % n
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 101)
        check = fold_check(check, min_max_sums(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
