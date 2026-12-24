#!/usr/bin/env python3
# LeetCode #3504: Longest Palindrome After
# Substring Concatenation II -- Python mirror
# of the star arm: Manacher radii give, for
# each position, the longest palindrome
# starting there (and, on reversed t, ending
# there); a two-row matching DP then maximizes
# 2k + best middle over all peel depths k.


def pal_starts(b):
    n = len(b)
    d1 = [0] * n
    l, r = 0, -1
    for i in range(n):
        k = 1 if i > r else min(d1[l + r - i], r - i + 1)
        while i - k >= 0 and i + k < n and b[i - k] == b[i + k]:
            k += 1
        d1[i] = k
        if i + k - 1 > r:
            l, r = i - k + 1, i + k - 1
    d2 = [0] * n
    l, r = 0, -1
    for i in range(n):
        k = 0 if i > r else min(d2[l + r - i + 1], r - i + 1)
        while i - k - 1 >= 0 and i + k < n and b[i - k - 1] == b[i + k]:
            k += 1
        d2[i] = k
        if i + k - 1 > r:
            l, r = i - k, i + k - 1
    odd_at = [-1] * n
    even_at = [-1] * n
    for c in range(n):
        odd_at[c - d1[c] + 1] = max(odd_at[c - d1[c] + 1], c)
        even_at[c - d2[c]] = max(even_at[c - d2[c]], c)
    starts = [0] * (n + 1)
    mo = me = -1
    for p in range(n):
        mo = max(mo, odd_at[p])
        me = max(me, even_at[p])
        starts[p] = max(2 * (mo - p) + 1, 2 * (me - p) if me > p else 0)
    return starts


def longest_palindrome(s, t):
    n, m = len(s), len(t)
    starts = pal_starts(s)
    rev_starts = pal_starts(t[::-1])
    ends = [rev_starts[m - j] for j in range(m + 1)]
    best = 0
    prev = [0] * (m + 1)
    for i in range(n, -1, -1):
        cur = [0] * (m + 1)
        for j in range(m + 1):
            k = prev[j - 1] + 1 if i < n and j > 0 and s[i] == t[j - 1] else 0
            cur[j] = k
            middle = max(starts[i + k], ends[j - k])
            best = max(best, 2 * k + middle)
        prev = cur
    return best


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    chars = []
    for _i in range(n):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % 3))
    return seed, "".join(chars)


def main():
    cases = [
        ("a", "a"),
        ("abc", "def"),
        ("b", "aaaa"),
        ("abcde", "ecdba"),
        ("a", "b"),
        ("ab", "ba"),
        ("ab", "ab"),
        ("aa", "aa"),
        ("abc", "cba"),
        ("abcd", "dcba"),
        ("xyz", "abc"),
        ("aab", "baa"),
        ("aaaa", "b"),
        ("race", "car"),
        ("ab", "a"),
        ("ba", "ab"),
        ("", ""),
        ("", "aa"),
        ("ab", ""),
    ]
    shown = [longest_palindrome(s, t) for s, t in cases]
    print(" ".join(str(x) for x in shown))
    # the big cases: both strings at the
    # constraint maximum length 1000. "a" * 1000
    # against "a" * 999 + "b" answers 1999, and
    # "ab" * 500 against "ba" * 500 answers 2000.
    # The checksum folds in both answers.
    check = fold_check(0, longest_palindrome("a" * 1000, "a" * 999 + "b"))
    check = fold_check(check, longest_palindrome("ab" * 500, "ba" * 500))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed 3504):
    # lengths in 1..=9 drawn first (s then t),
    # then the letters of s, then of t, each in
    # 'a'..'c'.
    seed = 3504
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 9
        seed, r = next_random(seed)
        m = 1 + r % 9
        seed, s = random_string(seed, n)
        seed, t = random_string(seed, m)
        check = fold_check(check, longest_palindrome(s, t))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
