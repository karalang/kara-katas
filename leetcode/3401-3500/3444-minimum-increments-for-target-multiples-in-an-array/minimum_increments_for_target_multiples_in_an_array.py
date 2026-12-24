#!/usr/bin/env python3
# LeetCode #3444: Minimum Increments for Target
# Multiples in an Array -- Python mirror of the star
# arm: subset lcm costs with a bitmask DP over
# covered-target masks, one element at a time.
# Raising an element to a multiple of every target
# in a subset S means raising it to a multiple of
# lcm(S). Subset lcms are capped at
# sum(target[j] - 1) + max(nums) + 1: covering each
# target separately on distinct elements costs at
# most sum(target[j] - 1), while a subset whose lcm
# exceeds the cap would cost more than that on any
# element, so pricing it at infinity is exact. The
# DP updates in place in decreasing-popcount mask
# order, so each element is used at most once --
# combining per-subset cheapest costs freely would
# undercount ([6, 5] / [4, 9] would give 5, not 6).

INF = 1000000000


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def minimum_increments_for_target_multiples_in_an_array(nums, target):
    m = len(target)
    if m == 0:
        return 0
    if len(nums) == 0:
        # outside the constraints: nothing to increment
        return -1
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
    return -1 if dp[full] >= INF else dp[full]


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = minimum_increments_for_target_multiples_in_an_array
    shown = [
        f([1, 2, 3], [4]),
        f([8, 4], [10, 5]),
        f([7, 9, 10], [7]),
        f([6, 5], [4, 9]),
        f([1], [1]),
        f([10], [3]),
        f([6, 10, 15], [6, 10, 15]),
        f([5, 5, 5, 5], [6, 10, 15, 30]),
        f([1, 1, 1, 1], [9973, 9967, 9949, 9941]),
        f([12, 18, 20], [8, 9, 5]),
        f([2, 4, 8, 16], [3, 5, 7, 11]),
        f([1, 10000], [9999, 2]),
        f([5, 6], []),
        f([], [3]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 32 elements, nums[i] =
    # 1 + (i * 7919) % 10000, target [360, 420, 540,
    # 630].
    big = [1 + (i * 7919) % 10000 for i in range(32)]
    print(f"big case: {len(big)} elements, answer {f(big, [360, 420, 540, 630])}")
    # 2000 random cases: 4..7 elements of 1..30 and
    # 1..4 targets of 1..15.
    seed = 3444
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 4 + r % 4
        seed, r = next_random(seed)
        m = 1 + r % 4
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 30)
        target = []
        for _j in range(m):
            seed, r = next_random(seed)
            target.append(1 + r % 15)
        check = fold_check(check, f(nums, target))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
