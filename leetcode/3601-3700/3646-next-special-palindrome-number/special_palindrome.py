#!/usr/bin/env python3
# LeetCode #3646: Next Special Palindrome
# Number -- the star arm mirrored in Python.
# A number is special when it is a palindrome
# and every digit k in it appears exactly k
# times (so 0 never appears); return the
# smallest special number strictly greater
# than n, for 0 <= n <= 10^15.
#
# A special number is determined by its set
# of digits: a subset of 1..9 with at most
# one odd digit, whose sum is the length.
# The first half holds floor(k / 2) copies
# of each digit k, the odd digit (if any)
# sits in the middle, and the second half
# mirrors the first. For the length of n,
# then the next length up, enumerate those
# subsets (recursive include/exclude with
# sum and odd-count pruning), generate every
# palindrome from every permutation of the
# half multiset, sort, dedup, and binary-
# search for the first entry strictly greater
# than n. Output is byte-identical to
# special_palindrome.kara.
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
            length, quotas, out):
    if digit == 10:
        if total == length and odd_count <= 1:
            generate_half(quotas, 0, total // 2,
                          0, middle, out)
        return
    subsets(digit + 1, total, odd_count,
            middle, length, quotas, out)
    if total + digit <= length and (
            digit % 2 == 0 or odd_count == 0):
        quotas[digit] = digit // 2
        next_middle = middle
        if digit % 2 == 1:
            next_middle = digit
        subsets(digit + 1, total + digit,
                odd_count + digit % 2,
                next_middle, length, quotas, out)
        quotas[digit] = 0


def all_of_length(length):
    out = []
    quotas = [0] * 10
    subsets(1, 0, 0, 0, length, quotas, out)
    out.sort()
    dedup = []
    for i, value in enumerate(out):
        if i == 0 or value != out[i - 1]:
            dedup.append(value)
    return dedup


def special_palindrome(n):
    length = len(str(n)) if n > 0 else 1
    while length <= 29:
        specials = all_of_length(length)
        lo, hi = 0, len(specials)
        while lo < hi:
            mid = (lo + hi) // 2
            if specials[mid] <= n:
                lo = mid + 1
            else:
                hi = mid
        if lo < len(specials):
            return specials[lo]
        length += 1
    return -1


# ---- test harness
# The first two cases are the examples:
# n = 2 answering 22 and n = 33 answering
# 212. Then extras in order: 0 and 1 (the
# smallest special is 1, so 1 itself steps
# to 22); 10 and 21, still below 22; 22
# itself, stepping to 212; 100; 212 itself,
# stepping to 333; 333 itself, stepping over
# the gap to 4444; 1000; 4443 and 4444, the
# latter stepping to 23332; 10000; 23331 and
# 23332, the latter stepping to 32323; 55555,
# the largest five-digit special, stepping
# over the widest gap in the harness to
# 244442; 200000, inside that gap; and
# 244441, one below 244442. Answers are
# printed space-separated on the first line:
# 22 212 1 22 22 22 212 212 333 4444 4444
# 4444 23332 23332 23332 32323 244442 244442
# 244442. Then a big case folding the 125
# constructed cases with x, y and z each in
# 0..4: n is the x-th of the specials [212,
# 333, 4444, 23332, 32323] minus 1 + 29y +
# 7z, so n sits just below a special (or, for
# the two smallest, sometimes below the
# previous one too) and the brute arm's gap
# stays under 150. And 1000 random cases
# from the LCG (seed 3646): each case first
# draws a kind in 0..3, then n uniform in a
# range just below a special -- kind 0 in
# 0..332, kind 1 in 4000..4443, kind 2 in
# 23000..23331, kind 3 in 243500..244441 --
# so every arm, including the incrementing
# brute arm, stays feasible (the widest
# random gap is 942) while n still reaches
# about 2.4 * 10^5; 78 of the 1000 answers
# have more digits than n. Every checksum
# folds an answer as check = (check * 131 +
# ans % 1000000007) % 1000000007, since an
# answer can exceed the modulus.
#


def fold(check, got):
    return (check * 131
            + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    kind = rng.next() % 4
    if kind == 0:
        return rng.next() % 333
    if kind == 1:
        return 4000 + rng.next() % 444
    if kind == 2:
        return 23000 + rng.next() % 332
    return 243500 + rng.next() % 942


def constructed_case(x, y, z):
    bases = [212, 333, 4444, 23332, 32323]
    return bases[x] - 1 - y * 29 - z * 7


def main():
    cases = [
        2, 33, 0, 1, 10, 21, 22, 100, 212,
        333, 1000, 4443, 4444, 10000, 23331,
        23332, 55555, 200000, 244441,
    ]
    shown = []
    for n in cases:
        shown.append(str(special_palindrome(n)))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                n = constructed_case(x, y, z)
                big = fold(
                    big, special_palindrome(n))
    print(f"big case: checksum {big}")
    rng = Lcg(3646)
    check = 0
    for _case in range(1000):
        n = random_case(rng)
        check = fold(
            check, special_palindrome(n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
