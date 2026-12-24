#!/usr/bin/env python3
# LeetCode #3407 bench -- Python: the star arm (split p at
# its one star, KMP-scan s for the earliest prefix
# occurrence, then KMP-scan the remainder for the suffix)
# on 300 random cases from the LCG: s of 8000..12000
# letters over a..d, pattern parts of 6..9 letters over
# a..d -- long enough that the prefix often never occurs
# and the first scan runs the whole string. The checksum
# folds in each case's answer as 1 or 0.


def kmp_end(h, start, pat):
    n = len(h)
    m = len(pat)
    if m == 0:
        return start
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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    letters = "abcd"
    seed = 3407
    check = 0
    for _ in range(300):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        s_chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            s_chars.append(letters[r % 4])
        s = "".join(s_chars)
        seed, r = next_random(seed)
        pre_len = 6 + r % 4
        p_chars = []
        for _i in range(pre_len):
            seed, r = next_random(seed)
            p_chars.append(letters[r % 4])
        p_chars.append("*")
        seed, r = next_random(seed)
        suf_len = 6 + r % 4
        for _i in range(suf_len):
            seed, r = next_random(seed)
            p_chars.append(letters[r % 4])
        p = "".join(p_chars)
        check = (check * 131 + int(has_match(s, p))) % 1000000007
    print(f"300 random cases: checksum {check}")


if __name__ == "__main__":
    main()
