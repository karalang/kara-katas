#!/usr/bin/env python3
# LeetCode #3444 bench -- Python: the star arm
# (subset lcm costs, bitmask DP over covered-target
# masks, one element at a time, in-place in
# decreasing-popcount mask order) on 40 random
# cases from the LCG: 1500..2500 elements of
# 1..10000 and 4 targets of 1000..10000. The
# checksum folds in each case's answer. Generation
# is inside the timed region.

INF = 1000000000


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def minimum_increments(nums, target):
    m = len(target)
    limit = sum(t - 1 for t in target) + max(nums) + 1
    lcms = [1] * (1 << m)
    for mask in range(1, 1 << m):
        l = 1
        capped = False
        for j in range(m):
            if mask >> j & 1:
                t = target[j]
                q = l // gcd(l, t)
                if q > limit // t:
                    capped = True
                else:
                    l = q * t
        lcms[mask] = limit + 1 if capped else l
    full = (1 << m) - 1
    order = sorted(range(full + 1), key=lambda mask: -bin(mask).count("1"))
    dp = [INF] * (full + 1)
    dp[0] = 0
    for x in nums:
        if dp[full] == 0:
            break
        costs = [INF] * (full + 1)
        for mask in range(1, full + 1):
            l = lcms[mask]
            if x == 0:
                costs[mask] = 0
            elif l <= limit:
                costs[mask] = (l - x % l) % l
        for mask in order:
            base = dp[mask]
            if base < INF:
                rem = full ^ mask
                sub = rem
                while sub != 0:
                    c = costs[sub]
                    if c < INF and base + c < dp[mask | sub]:
                        dp[mask | sub] = base + c
                    sub = (sub - 1) & rem
    return dp[full]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3444
    check = 0
    for _case in range(40):
        seed, r = next_random(seed)
        n = 1500 + r % 1001
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 10000)
        target = []
        for _j in range(4):
            seed, r = next_random(seed)
            target.append(1000 + r % 9001)
        check = (check * 131 + minimum_increments(nums, target)) % 1000000007
    print(f"40 queries: checksum {check}")


if __name__ == "__main__":
    main()
