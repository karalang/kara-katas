#!/usr/bin/env python3
# LeetCode #3557: Find Maximum Number
# of Non-Intersecting Substrings --
# Python mirror of the star arm: greedy
# by earliest finish, keeping each
# letter's first occurrence since the
# last cut and taking a substring as
# soon as a letter repeats at distance
# at least 3, then resetting. Output
# is byte-identical to the Kara arms.


def max_substrings(word):
    first = [-1] * 26
    count = 0
    for i, b in enumerate(word.encode()):
        c = b - 97
        if first[c] != -1 and first[c] <= i - 3:
            count += 1
            first = [-1] * 26
        elif first[c] == -1:
            first[c] = i
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    kind = draw % 10
    if kind < 6:
        alpha = 3
    elif kind < 9:
        alpha = 6
    else:
        alpha = 26
    seed, draw = next_random(seed)
    n = 1 + draw % 18
    chars = []
    for _ in range(n):
        seed, draw = next_random(seed)
        chars.append(chr(97 + draw % alpha))
    return seed, "".join(chars)


def fold_check(check, got):
    return (check * 131 + got % 1000000007 + 1) % 1000000007


def main():
    cases = [
        "abcdeafdef", "bcdaaaab", "a",
        "aaa", "aaaa", "aaab", "abca",
        "abcb", "abcd", "aaaaa",
        "aaaaaaaa", "abcaabca",
        "abcdabcd", "abccba", "abcabcab",
        "aabbaabb",
    ]
    shown = [max_substrings(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for c in range(26):
        for length in [4, 8, 12]:
            big = fold_check(
                big, max_substrings(chr(97 + c) * length))
    for alpha in [2, 3, 4, 6, 13, 26]:
        for n in [8, 12, 16, 20, 24]:
            plain = "".join(
                chr(97 + (i % alpha)) for i in range(n))
            big = fold_check(big, max_substrings(plain))
            strided = "".join(
                chr(97 + ((i * 7) % alpha))
                for i in range(n))
            big = fold_check(big, max_substrings(strided))
    for pat in ["abca", "aaab", "abcd", "abcc",
                "aaaa", "abcab", "aabb"]:
        for k in range(1, 7):
            big = fold_check(big, max_substrings(pat * k))
    source = "abcdeafdefbcdaaaab"
    for length in range(1, 19):
        big = fold_check(
            big, max_substrings(source[:length]))
    reversed_source = "baaaadcbfedfaedcba"
    for length in range(1, 19):
        big = fold_check(
            big, max_substrings(reversed_source[:length]))
    print(f"big case: checksum {big}")
    seed = 3557
    check = 0
    for _case in range(1000):
        seed, s = random_case(seed)
        check = fold_check(check, max_substrings(s))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
