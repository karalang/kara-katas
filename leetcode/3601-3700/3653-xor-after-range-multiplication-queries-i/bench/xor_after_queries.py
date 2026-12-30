#!/usr/bin/env python3
# Bench for LeetCode #3653: the star
# arm on 120 cases generated in the
# loop. Each case has n = 1000 and
# q = 1000 (both at the constraint
# ceiling) drawn from the LCG seeded
# 3653 -- state = (state * 1103515245
# + 12345) % 2147483648, draw =
# state / 65536 -- continuing across
# cases. First nums, uniform in
# 1..10^9. Then each query: l uniform
# in 0..999, r uniform in l..999, k
# uniform in 1..16 (narrow strides, so
# a query hits a few dozen elements on
# average and the simulation does real
# work), v uniform in 1..100000.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans) %
# 1000000007 and prints "120 cases:
# checksum N".

MOD = 1000000007


def xor_after_queries(nums, queries):
    if not nums:
        return 0
    a = list(nums)
    for l, r, k, v in queries:
        for idx in range(l, r + 1, k):
            a[idx] = (a[idx] * v) % MOD
    ans = 0
    for x in a:
        ans ^= x
    return ans


def main():
    state = 3653
    check = 0
    for _case in range(120):
        nums = []
        for _i in range(1000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(1 + (state // 65536)
                        % 1000000000)
        queries = []
        for _j in range(1000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            l = (state // 65536) % 1000
            state = (state * 1103515245
                     + 12345) % 2147483648
            r = l + (state // 65536) % (1000 - l)
            state = (state * 1103515245
                     + 12345) % 2147483648
            k = 1 + (state // 65536) % 16
            state = (state * 1103515245
                     + 12345) % 2147483648
            v = 1 + (state // 65536) % 100000
            queries.append([l, r, k, v])
        ans = xor_after_queries(nums, queries)
        check = (check * 131 + ans) % MOD
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
