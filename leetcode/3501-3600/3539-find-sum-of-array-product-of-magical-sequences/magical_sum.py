#!/usr/bin/env python3
# LeetCode #3539: Find Sum of Array
# Product of Magical Sequences --
# Python mirror of the star arm: an
# iterative DP over index positions with
# state (used, bits, carry), choosing
# each index's count c with weight
# C(used + c, c) * nums[i]^c, settling
# bit i as (c + carry) % 2 and passing
# (c + carry) / 2 on; positions past
# the last index flush the carry with
# c = 0. The Kara arm keeps the state
# in a dense flat table; here it is a
# dict of the reachable states, which
# is the same DP with a sparser
# representation (the dense table's
# zero-checking loops are what make
# the compiled arm fast and would only
# slow Python down). Binomial
# coefficients are math.comb reduced
# modulo MOD where Kara hand-builds
# Pascal's rule (no comb / binomial /
# choose in the language; probed E0100
# / E0236), and nums[i]^c is repeated
# multiplication in both. Out of
# constraint, k > m or k < 0 answers 0
# and m = 0 answers 1 exactly when
# k = 0.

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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 4
    seed, r = next_random(seed)
    m = 1 + r % 7
    seed, r = next_random(seed)
    k = 1 + r % m
    nums = []
    for _ in range(n):
        seed, hi = next_random(seed)
        seed, lo = next_random(seed)
        nums.append(1 + (hi * 32768 + lo) % 100000000)
    return seed, m, k, nums


def big_case():
    seed = 1234567
    nums = []
    for _ in range(5):
        seed, hi = next_random(seed)
        seed, lo = next_random(seed)
        nums.append(1 + (hi * 32768 + lo) % 100000000)
    return 8, 4, nums


def fold_answer(check, answer):
    return (check * 131 + answer) % 1000000007


def main():
    ms = [5, 2, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6, 2, 2]
    ks = [5, 2, 1, 1, 1, 2, 1, 2, 1, 2, 1, 3, 1, 3]
    cases = [
        [1, 10, 100, 10000, 1000000],
        [5, 4, 3, 2, 1],
        [28],
        [1, 2, 3],
        [1, 1],
        [1, 1],
        [2, 3],
        [2, 3],
        [1],
        [1],
        [10, 1],
        [1, 2, 3],
        [100000000, 100000000],
        [5, 5],
    ]
    shown = [str(magical_sum(m, k, nums))
             for m, k, nums in zip(ms, ks, cases)]
    print(" ".join(shown))
    big_m, big_k, big_nums = big_case()
    print(f"big case: checksum "
          f"{fold_answer(0, magical_sum(big_m, big_k, big_nums))}")
    # 1000 random cases from the LCG (seed
    # 3539), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3539
    check = 0
    for _case in range(1000):
        seed, m, k, nums = random_case(seed)
        check = fold_answer(check, magical_sum(m, k, nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
