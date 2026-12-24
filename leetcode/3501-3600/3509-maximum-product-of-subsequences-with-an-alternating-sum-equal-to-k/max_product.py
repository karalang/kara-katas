#!/usr/bin/env python3
# LeetCode #3509: Maximum Product of
# Subsequences With an Alternating Sum Equal
# to K -- Python mirror of the star arm: a DP
# over products whose states are bitsets of
# alternating sums (here Python ints, bit
# s + bound for sum s), one bitset per
# (product, parity). Taking x maps p to p * x
# and shifts the bitset by +x or -x, flipping
# parity; each x also starts a fresh
# subsequence [x]. Products over limit sit in
# a sentinel bucket limit + 1 (a later 0
# brings them back to 0), x = 0 ORs every
# reachable bitset into product 0, and only
# reachable products are iterated, descending
# (source bitsets are snapshotted, since
# x = 1, p = 0 and the sentinel map a product
# to itself).


def max_product(nums, k, limit):
    n = len(nums)
    bound = 12 * ((n + 1) // 2)
    if k > bound or k < -bound:
        return -1
    sent = limit + 1
    dp = [0] * (2 * (limit + 2))
    reach = [False] * (limit + 2)
    products = []
    for x in nums:
        pending = []
        if x == 0:
            or0 = 0
            or1 = 0
            for p in products:
                or0 |= dp[2 * p]
                or1 |= dp[2 * p + 1]
            dp[0] |= or1
            dp[1] |= or0
            if not reach[0]:
                reach[0] = True
                pending.append(0)
        else:
            for p in reversed(products):
                q = p * x
                if q > limit:
                    q = sent
                s0, s1 = dp[2 * p], dp[2 * p + 1]
                dp[2 * q + 1] |= s0 << x
                dp[2 * q] |= s1 >> x
                if not reach[q]:
                    reach[q] = True
                    pending.append(q)
        p0 = x if x <= limit else sent
        dp[2 * p0 + 1] |= 1 << (x + bound)
        if not reach[p0]:
            reach[p0] = True
            pending.append(p0)
        if pending:
            products.extend(pending)
            products.sort()
    bit = 1 << (k + bound)
    for p in range(limit, -1, -1):
        if reach[p] and (dp[2 * p] & bit or dp[2 * p + 1] & bit):
            return p
    return -1


def fold_check(check, got):
    # got + 1 keeps the fold non-negative when
    # got is -1, and distinguishes -1 from 0.
    return (check * 131 + (got + 1)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        [1, 2, 3],
        [0, 2, 3],
        [2, 2, 3, 3],
        [0],
        [0],
        [1],
        [1, 1],
        [1, 1],
        [6, 0],
        [5, 0, 3],
        [12],
        [12, 0],
        [2, 3],
        [3, 3, 3],
        [0, 0],
        [10, 10],
        [4, 1, 4],
        [7],
        [7],
    ]
    ks = [
        2, -5, 0, 0, 1, 1, 0, 2, 6, 2,
        12, 12, -1, 3, 0, 0, 4, 100000, -100000,
    ]
    limits = [
        10, 12, 9, 1, 1, 1, 1, 5, 5, 10,
        5, 5, 6, 27, 7, 99, 16, 5000, 5000,
    ]
    shown = [
        max_product(cases[i], ks[i], limits[i])
        for i in range(len(cases))
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 20 values in 0..=12, then k in
    # -20..=20, then limit in 1..=5000, from the
    # LCG (seed 1234567). 20 keeps the brute arm's
    # subset enumeration feasible on the same
    # input.
    seed = 1234567
    big = []
    for _i in range(20):
        seed, r = next_random(seed)
        big.append(r % 13)
    seed, r = next_random(seed)
    big_k = r % 41 - 20
    seed, r = next_random(seed)
    big_limit = 1 + r % 5000
    big_got = max_product(big, big_k, big_limit)
    print(f"big case: checksum {fold_check(0, big_got)}")
    # 1000 random cases from the LCG (seed 3509):
    # length in 1..=10 drawn first, then values
    # in 0..=6 (so 0s and 1s are common), then k
    # in -12..=12, then limit in 1..=60. Small n
    # keeps the brute arm's subset enumeration
    # feasible on the identical generation.
    seed = 3509
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 7)
        seed, r = next_random(seed)
        k = r % 25 - 12
        seed, r = next_random(seed)
        limit = 1 + r % 60
        check = fold_check(check, max_product(nums, k, limit))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
