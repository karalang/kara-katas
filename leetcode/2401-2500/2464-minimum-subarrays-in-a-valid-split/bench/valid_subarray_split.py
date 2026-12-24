#!/usr/bin/env python3
# LeetCode #2464 bench -- Python: the star arm (DP from the
# right with a prime-factor last-occurrence table) on 400
# random cases from the LCG: 1..1000 elements each, values
# 1..32768 (the LCG output range, shifted by one).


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


def main():
    seed = 2464
    check = 0
    for _ in range(400):
        seed, r = next_random(seed)
        n = 1 + r % 1000
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r)
        got = valid_subarray_split(nums)
        check = (check * 131 + got + 2) % 1000000007
    print(f"400 random cases: checksum {check}")


if __name__ == "__main__":
    main()
