#!/usr/bin/env python3
# LeetCode #3460: Longest Common Prefix After at Most One
# Removal -- Python mirror of the star arm: two pointers,
# one skip. Matching letters advance both pointers; the
# first mismatch spends the one removal on s[i]; a second
# mismatch ends the prefix. The answer is how far j got.


def longest_common_prefix(s, t):
    n = len(s)
    m = len(t)
    i = 0
    j = 0
    removed = False
    while i < n and j < m:
        if s[i] == t[j]:
            i += 1
            j += 1
        elif removed:
            break
        else:
            removed = True
            i += 1
    return j


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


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
        longest_common_prefix("madxa", "madam"),
        longest_common_prefix("leetcode", "eetcode"),
        longest_common_prefix("one", "one"),
        longest_common_prefix("a", "b"),
        longest_common_prefix("a", "a"),
        longest_common_prefix("ab", "b"),
        longest_common_prefix("ab", "a"),
        longest_common_prefix("ba", "a"),
        longest_common_prefix("abc", "bc"),
        longest_common_prefix("abc", "ac"),
        longest_common_prefix("abc", "adc"),
        longest_common_prefix("aaaa", "aaa"),
        longest_common_prefix("aaaa", "aaaa"),
        longest_common_prefix("zyx", "xyz"),
        longest_common_prefix("aab", "aaab"),
        longest_common_prefix("aaab", "aab"),
        longest_common_prefix("abcd", "abxd"),
        longest_common_prefix("abxcd", "abcd"),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: s is "b" followed by 99999 copies of "a"
    # and t is 100000 copies of "a" (both at the constraint
    # maximum), so removing s[0] matches 99999 letters.
    print(f"big case: {longest_common_prefix('b' + 'a' * 99999, 'a' * 100000)}")
    # 2000 random cases: s and t of 1..40 letters over the
    # first 1..4 letters of the alphabet.
    seed = 3460
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 40
        seed, r = next_random(seed)
        m = 1 + r % 40
        seed, r = next_random(seed)
        alpha = 1 + r % 4
        seed, s = random_string(seed, n, alpha)
        seed, t = random_string(seed, m, alpha)
        check = fold_check(check, longest_common_prefix(s, t))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
