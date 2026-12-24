#!/usr/bin/env python3
# LeetCode #3517: Smallest Palindromic
# Rearrangement I -- Python mirror of the
# star arm: counting sort over the 26
# letters. Half of each letter's count, in
# 'a'..'z' order, forms the smallest left
# half; then the odd-count letter, if any;
# then the half reversed.


def smallest_palindrome(s):
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    half = []
    middle = ""
    for c in range(26):
        half.append(chr(97 + c) * (counts[c] // 2))
        if counts[c] % 2 == 1:
            middle = chr(97 + c)
    left = "".join(half)
    return left + middle + left[::-1]


def fold_check(check, got):
    check = (check * 131 + len(got)) % 1000000007
    for ch in got:
        check = (check * 131 + (ord(ch) - 97 + 1)) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def make_palindrome(seed, half, alpha, mid):
    left = []
    for _i in range(half):
        seed, r = next_random(seed)
        left.append(chr(97 + r % alpha))
    out = list(left)
    if mid == 1:
        seed, r = next_random(seed)
        out.append(chr(97 + r % alpha))
    out.extend(reversed(left))
    return seed, "".join(out)


def main():
    cases = [
        "z",
        "babab",
        "daccad",
        "a",
        "aa",
        "baab",
        "abcba",
        "cbaabc",
        "zyz",
        "aaaa",
        "dcbaabcd",
        "racecar",
        "zzazz",
        "bcaacb",
    ]
    shown = [smallest_palindrome(s) for s in cases]
    print(" ".join(shown))
    # the big case: a palindrome of length 9
    # (left half 4 letters in a..z plus a
    # middle letter) from the LCG (seed
    # 1234567). Length 9 keeps the brute
    # arm's permutation walk feasible on the
    # identical generation.
    seed, big = make_palindrome(1234567, 4, 26, 1)
    print(f"big case: checksum {fold_check(0, smallest_palindrome(big))}")
    # 1000 random cases from the LCG (seed
    # 3517): left-half length in 0..=3 drawn
    # first, then the middle flag in 0..=1
    # (forced to 1 when the half is empty, so
    # the length is at least 1), then the
    # half letters and any middle letter in
    # a..d. Small lengths keep the brute arm
    # feasible on the identical generation.
    seed = 3517
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        half = r % 4
        seed, r = next_random(seed)
        mid = r % 2
        if half == 0:
            mid = 1
        seed, s = make_palindrome(seed, half, 4, mid)
        check = fold_check(check, smallest_palindrome(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
