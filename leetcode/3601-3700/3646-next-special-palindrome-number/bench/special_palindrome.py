#!/usr/bin/env python3
# Bench for LeetCode #3646: the star arm's
# enumeration precomputed once -- all 6986
# special palindromes of length at most 17,
# generated from every digit subset of 1..9
# with at most one odd digit, sorted and
# deduped -- then 800000 queries answered by
# binary search for the first special strictly
# greater than n. Queries come from the LCG
# seeded 3646 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536):
# four draws combine base-32768 into a value
# below 2^60, reduced modulo 10^15 + 1, so n
# ranges over the full constraint interval
# 0..10^15. Generation is inside the timed
# region for every implementation. The sink
# folds every answer as check = (check * 131
# + ans % 1000000007) % 1000000007 and prints
# "800000 cases: checksum N".
#


def build_palindrome(half_value, half_len,
                     middle):
    rev = 0
    t = half_value
    while t > 0:
        rev = rev * 10 + t % 10
        t //= 10
    value = half_value
    if middle > 0:
        value = value * 10 + middle
    return value * 10 ** half_len + rev


def generate_half(quotas, pos, half_len,
                  half_value, middle, out):
    if pos == half_len:
        out.append(build_palindrome(
            half_value, half_len, middle))
        return
    for d in range(1, 10):
        if quotas[d] > 0:
            quotas[d] -= 1
            generate_half(
                quotas, pos + 1, half_len,
                half_value * 10 + d, middle, out)
            quotas[d] += 1


def subsets(digit, total, odd_count, middle,
            quotas, out):
    if digit == 10:
        if total >= 1 and odd_count <= 1:
            generate_half(quotas, 0, total // 2,
                          0, middle, out)
        return
    subsets(digit + 1, total, odd_count,
            middle, quotas, out)
    if total + digit <= 17 and (
            digit % 2 == 0 or odd_count == 0):
        quotas[digit] = digit // 2
        next_middle = middle
        if digit % 2 == 1:
            next_middle = digit
        subsets(digit + 1, total + digit,
                odd_count + digit % 2,
                next_middle, quotas, out)
        quotas[digit] = 0


def all_special():
    out = []
    quotas = [0] * 10
    subsets(1, 0, 0, 0, quotas, out)
    out.sort()
    dedup = []
    for i, value in enumerate(out):
        if i == 0 or value != out[i - 1]:
            dedup.append(value)
    return dedup


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    specials = all_special()
    rng = Lcg(3646)
    check = 0
    for _q in range(800000):
        value = 0
        for _i in range(4):
            value = value * 32768 + rng.next()
        n = value % 1000000000000001
        lo, hi = 0, len(specials)
        while lo < hi:
            mid = (lo + hi) // 2
            if specials[mid] <= n:
                lo = mid + 1
            else:
                hi = mid
        ans = specials[lo]
        check = (check * 131
                 + ans % 1000000007) % 1000000007
    print(f"800000 cases: checksum {check}")


if __name__ == "__main__":
    main()
