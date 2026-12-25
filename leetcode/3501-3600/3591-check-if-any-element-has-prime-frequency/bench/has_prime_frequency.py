#!/usr/bin/env python3
# Bench for LeetCode #3591: the star arm on
# 30000 cases of n = 100 (the constraint
# ceiling), generated in the loop. In case c
# the base value at index i is
# ((i % 25) * 37 + c * 17) % 101: each
# residue i % 25 occurs exactly four times
# and r -> (37r + 17c) % 101 is injective
# for r in 0..24, so the base case has 25
# values with frequency 4 each -- composite,
# so the answer is false and the scan of the
# frequency table runs to the end. In every
# third case (c % 3 == 0) the first two
# slots are stolen to the value 100, leaving
# their base values with frequency 3 (prime)
# and giving 100 two extra occurrences, so
# exactly those cases answer true. Scaling
# is by many in-constraint cases, since one
# case is capped at n = 100. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + bit) %
# 1000000007, bit 1 for true and 0 for
# false, and prints "30000 cases: checksum
# N".


def has_prime_frequency(nums):
    n = len(nums)
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            m = p * p
            while m <= n:
                is_prime[m] = False
                m += p
        p += 1
    counts = [0] * 101
    for x in nums:
        counts[x] += 1
    for c in counts:
        if c >= 2 and is_prime[c]:
            return True
    return False


def main():
    check = 0
    for c in range(30000):
        nums = []
        for i in range(100):
            if c % 3 == 0 and i < 2:
                nums.append(100)
            else:
                nums.append(((i % 25) * 37
                             + c * 17) % 101)
        bit = 1 if has_prime_frequency(nums) else 0
        check = (check * 131 + bit) % 1000000007
    print(f"30000 cases: checksum {check}")


if __name__ == "__main__":
    main()
