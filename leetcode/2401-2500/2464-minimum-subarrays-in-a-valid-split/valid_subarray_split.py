#!/usr/bin/env python3
# LeetCode #2464: Minimum Subarrays in a Valid Split --
# Python mirror of the star arm: DP from the right with a
# prime-factor last-occurrence table. f[i] is the fewest
# subarrays covering the suffix starting at i; for each
# prime p the table keeps, over every end already swept past
# divisible by p, the smallest remainder f[j + 1], so the
# best continuation from i is a lookup per distinct prime
# factor of nums[i], plus the singleton when nums[i] > 1.


def prime_factors(x):
    factors = []
    rest = x
    d = 2
    while d * d <= rest:
        if rest % d == 0:
            factors.append(d)
            while rest % d == 0:
                rest //= d
        d = 3 if d == 2 else d + 2
    if rest > 1:
        factors.append(rest)
    return factors


def valid_subarray_split(nums):
    n = len(nums)
    if n == 0:
        return 0
    max_v = max(nums)
    inf = n + 1
    best_for_prime = [inf] * (max_v + 1)
    f = [inf] * (n + 1)
    f[n] = 0
    for i in range(n - 1, -1, -1):
        factors = prime_factors(nums[i])
        rest_best = f[i + 1] if nums[i] > 1 else inf
        for p in factors:
            if best_for_prime[p] < rest_best:
                rest_best = best_for_prime[p]
        if rest_best <= n:
            f[i] = rest_best + 1
        for p in factors:
            if f[i + 1] < best_for_prime[p]:
                best_for_prime[p] = f[i + 1]
    return -1 if f[0] > n else f[0]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 9
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 12)
    return seed, nums


def main():
    shown = [
        valid_subarray_split([2,6,3,4,3]),
        valid_subarray_split([3,5]),
        valid_subarray_split([1,2,1]),
        valid_subarray_split([2]),
        valid_subarray_split([1]),
        valid_subarray_split([6,1,6]),
        valid_subarray_split([2,6,5,3]),
        valid_subarray_split([2,6,1,3]),
        valid_subarray_split([3,5,7]),
        valid_subarray_split([6,10,15]),
        valid_subarray_split([100000]),
        valid_subarray_split([99991,2]),
        valid_subarray_split([99991,99991]),
        valid_subarray_split([1,6,10]),
        valid_subarray_split([6,10,1]),
        valid_subarray_split([]),
        valid_subarray_split([30,42,70,105]),
        valid_subarray_split([8,9,25,49]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every array of length 0..6 over {1, 2, 3, 6}
    # (base-4 codes) -- 5461 combos
    check = 0
    total = 0
    for n in range(0, 7):
        for code in range(4 ** n):
            nums = []
            rest = code
            for _ in range(n):
                nums.append([1, 2, 3, 6][rest % 4])
                rest //= 4
            got = valid_subarray_split(nums)
            total += got
            check = (check * 131 + got + 2) % 1000000007
    print(f"big sweep: 5461 combos, {total} subarrays in all, checksum {check}")
    seed = 2464
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        got = valid_subarray_split(nums)
        total += got
        check = (check * 131 + got + 2) % 1000000007
    print(f"2000 random cases: {total} subarrays in all, checksum {check}")


if __name__ == "__main__":
    main()
