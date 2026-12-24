#!/usr/bin/env python3
# LeetCode #3455 bench -- Python: the star arm (split p into
# three parts, KMP occurrence lists, nearest-combine by
# bisect_left) on 500 random cases from the LCG: s of
# 8000..12000 letters over a..d, pattern parts of 2..5 letters
# over a..d. The checksum folds in each case's answer.

from bisect import bisect_left


def occurrences(s, part):
    n, m = len(s), len(part)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []
    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if part[i] == part[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            i += 1
    out = []
    j = 0
    i = 0
    while i < n:
        if s[i] == part[j]:
            i += 1
            j += 1
            if j == m:
                out.append(i - m)
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return out


def shortest_matching_substring(s, p):
    a, b, c = p.split("*")
    oa = occurrences(s, a)
    ob = occurrences(s, b)
    oc = occurrences(s, c)
    best = -1
    for start in oa:
        bi = bisect_left(ob, start + len(a))
        if bi >= len(ob):
            continue
        ci = bisect_left(oc, ob[bi] + len(b))
        if ci >= len(oc):
            continue
        cand = oc[ci] + len(c) - start
        if best == -1 or cand < best:
            best = cand
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3455
    check = 0
    for _ in range(500):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        s_chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            s_chars.append("abcd"[r % 4])
        p_chars = []
        for part in range(3):
            if part > 0:
                p_chars.append("*")
            seed, r = next_random(seed)
            plen = 2 + r % 4
            for _j in range(plen):
                seed, r = next_random(seed)
                p_chars.append("abcd"[r % 4])
        got = shortest_matching_substring("".join(s_chars), "".join(p_chars))
        check = (check * 131 + got) % 1000000007
    print(f"500 random cases: checksum {check}")


if __name__ == "__main__":
    main()
