#!/usr/bin/env python3
# LeetCode #3456: Find Special Substring of Length K --
# Python mirror of the star arm: a special substring is
# exactly a maximal run of one letter whose length is k, so
# groupby over the string -- grouping adjacent equal letters
# -- answers the question in one chain.

from itertools import groupby


def has_special_substring(s, k):
    return any(len(list(run)) == k for _letter, run in groupby(s))


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(ord("a") + r % m))
    return seed, "".join(chars)


def main():
    shown = [
        has_special_substring("aaabaaa", 3),
        has_special_substring("abc", 2),
        has_special_substring("a", 1),
        has_special_substring("aaa", 3),
        has_special_substring("aaa", 2),
        has_special_substring("aaa", 1),
        has_special_substring("ab", 1),
        has_special_substring("aaab", 2),
        has_special_substring("aaab", 1),
        has_special_substring("aabbaa", 2),
        has_special_substring("aabbaa", 1),
        has_special_substring("abc", 3),
        has_special_substring("abcaaa", 3),
        has_special_substring("aa", 3),
    ]
    print(" ".join(str(x).lower() for x in shown))
    # the big line: "aaab" repeated 2500 times (10000 letters),
    # whose a-runs are all exactly 3 long, at k = 3.
    print(f"big case: {str(has_special_substring('aaab' * 2500, 3)).lower()}")
    # 2000 random cases: 1..100 letters over the first 1..3
    # letters of the alphabet, k in 1..n.
    seed = 3456
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        seed, r = next_random(seed)
        m = 1 + r % 3
        seed, r = next_random(seed)
        k = 1 + r % n
        seed, s = random_string(seed, n, m)
        check = fold_check(check, has_special_substring(s, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
