#!/usr/bin/env python3
# LeetCode #3407: Substring Matching Pattern -- Python
# mirror of the star arm: split p at its one star into a
# prefix and a suffix, take the earliest prefix occurrence
# (it leaves the longest remainder), then search the
# remainder for the suffix, both searches by KMP. An empty
# part matches at the current gap.


def kmp_end(h, start, pat):
    n = len(h)
    m = len(pat)
    if m == 0:
        # an empty part matches immediately, at the gap
        return start
    # KMP failure table: lps[i] is the length of the longest
    # proper prefix of pat[0..=i] that is also a suffix of it.
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pat[i] == pat[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            i += 1
    j = 0
    i2 = start
    while i2 < n:
        if h[i2] == pat[j]:
            i2 += 1
            j += 1
            if j == m:
                return i2
        elif j > 0:
            j = lps[j - 1]
        else:
            i2 += 1
    return -1


def has_match(s, p):
    pre, suf = p.split("*", 1)
    end = kmp_end(s, 0, pre)
    if end == -1:
        return False
    return kmp_end(s, end, suf) != -1


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        has_match("leetcode", "ee*e"),
        has_match("car", "c*v"),
        has_match("luck", "u*"),
        has_match("a", "*"),
        has_match("a", "*a"),
        has_match("a", "a*"),
        has_match("ba", "a*b"),
        has_match("aa", "a*a"),
        has_match("ab", "ab*ab"),
        has_match("abc", "*d"),
        has_match("abc", "d*"),
        has_match("aaaa", "aa*aa"),
        has_match("aaa", "aa*aa"),
        has_match("leetcode", "l*e"),
        has_match("car", "*r"),
    ]
    print(" ".join(str(int(x)) for x in shown))
    # the big line: 600 copies of 'a' against "a*b" -- the
    # prefix sits at the very start and the suffix never
    # occurs, so every arm scans the whole string and the
    # answer is false.
    big = "a" * 600
    print(f"big case: {int(has_match(big, 'a*b'))}")
    # 2000 random cases: s of 1..12 letters over a..c and a
    # pattern whose two parts are 0..3 letters over a..c --
    # the small alphabet keeps matches and misses both
    # common, and empty parts occur often.
    letters = "abc"
    seed = 3407
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        s_chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            s_chars.append(letters[r % 3])
        s = "".join(s_chars)
        seed, r = next_random(seed)
        pre_len = r % 4
        p_chars = []
        for _i in range(pre_len):
            seed, r = next_random(seed)
            p_chars.append(letters[r % 3])
        p_chars.append("*")
        seed, r = next_random(seed)
        suf_len = r % 4
        for _i in range(suf_len):
            seed, r = next_random(seed)
            p_chars.append(letters[r % 3])
        p = "".join(p_chars)
        check = fold_check(check, int(has_match(s, p)))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
