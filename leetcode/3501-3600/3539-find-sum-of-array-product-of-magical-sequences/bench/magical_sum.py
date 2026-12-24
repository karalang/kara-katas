#!/usr/bin/env python3
# LeetCode #3539 bench -- Python: the
# star arm (iterative DP over index
# positions with used / bits / carry
# state) on 16 cases at the constraint
# maximum m = 30, n = 50, with k in
# 12..=18 drawn per case. Each case
# draws k first, then 50 values in
# 1..=10^8 from the LCG (seed 3539, two
# draws per value). Generation is
# inside the timed region. The checksum
# folds in every answer as
# check = (check * 131 + x) % 1000000007.
# As in magical_sum.py the state is a
# dict of reachable states rather than
# the compiled mirrors' dense flat
# table, and binomial coefficients are
# math.comb reduced modulo MOD where
# they hand-build Pascal's rule.

from math import comb

MOD = 1000000007


def magical_sum(m, k, nums):
    if m < 0 or k < 0 or k > m:
        return 0
    if m == 0:
        return 1
    positions = len(nums)
    rest = m
    while rest > 0:
        positions += 1
        rest //= 2
    dp = {(0, 0, 0): 1}
    for pos in range(positions):
        pw = [1] * (m + 1)
        if pos < len(nums):
            for c in range(1, m + 1):
                pw[c] = pw[c - 1] * (nums[pos] % MOD) % MOD
        nd = {}
        for (used, bits, carry), v in dp.items():
            max_c = m - used if pos < len(nums) else 0
            for c in range(max_c + 1):
                tot = c + carry
                nbits = bits + tot % 2
                if nbits > k:
                    continue
                key = (used + c, nbits, tot // 2)
                w = v * (comb(used + c, c) % MOD) % MOD * pw[c] % MOD
                nd[key] = (nd.get(key, 0) + w) % MOD
        dp = nd
    return dp.get((m, k, 0), 0)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3539
    check = 0
    for _case in range(16):
        seed, r = next_random(seed)
        k = 12 + r % 7
        nums = []
        for _ in range(50):
            seed, hi = next_random(seed)
            seed, lo = next_random(seed)
            nums.append(1 + (hi * 32768 + lo) % 100000000)
        check = (check * 131 + magical_sum(30, k, nums)) % MOD
    print(f"16 cases: checksum {check}")


if __name__ == "__main__":
    main()
