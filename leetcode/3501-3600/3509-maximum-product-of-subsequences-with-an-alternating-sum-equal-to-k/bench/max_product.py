#!/usr/bin/env python3
# LeetCode #3509 bench -- Python: the star arm
# (a DP over products whose states are bitsets
# of alternating sums, here Python ints,
# sentinel bucket for products over limit) on
# 60 random cases of 150 values in 0..=12 with
# k in -100..=100 and limit 5000 from the LCG
# (seed 3509; per case the 150 values are drawn
# first, then k). Generation is inside the
# timed region. The checksum folds in each
# answer + 1, so -1 and 0 fold differently.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3509
    check = 0
    for _case in range(60):
        nums = []
        for _i in range(150):
            seed, r = next_random(seed)
            nums.append(r % 13)
        seed, r = next_random(seed)
        k = r % 201 - 100
        got = max_product(nums, k, 5000)
        check = (check * 131 + (got + 1)) % 1000000007
    print(f"60 random cases: checksum {check}")


if __name__ == "__main__":
    main()
