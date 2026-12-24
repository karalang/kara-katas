#!/usr/bin/env python3
# LeetCode #3455: Shortest Matching Substring --
# Python mirror of the star arm: split p at its two stars into
# three literal parts, find every occurrence of each part in s
# with KMP, then combine nearest neighbours -- for each A, the
# earliest B starting at or after A's end and the earliest C
# starting at or after that B's end (bisect_left into the
# sorted occurrence lists). An empty part occurs at every
# position 0..len(s).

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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        shortest_matching_substring("abaacbaecebce", "ba*c*ce"),
        shortest_matching_substring("baccbaadbc", "cc*baa*adb"),
        shortest_matching_substring("a", "**"),
        shortest_matching_substring("madlogic", "*adlogi*"),
        shortest_matching_substring("aaaa", "a*a*"),
        shortest_matching_substring("abc", "*b*"),
        shortest_matching_substring("ba", "a**b"),
        shortest_matching_substring("aaaaaa", "aa*aa*aa"),
        shortest_matching_substring("xyz", "**z"),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: "abcdefghij" repeated 300 times (3000
    # letters) against "ab*cd*ef", whose three parts already
    # sit consecutively at the start, so the answer is the
    # parts' total length, 6.
    big = "abcdefghij" * 300
    print(f"big case: shortest {shortest_matching_substring(big, 'ab*cd*ef')}")
    # 2000 random cases: s of 1..40 letters over a..c, and a
    # pattern whose three parts are each 0..3 letters over
    # a..c, joined by the two stars.
    seed = 3455
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 40
        s_chars = []
        for _i in range(n):
            seed, r = next_random(seed)
            s_chars.append("abc"[r % 3])
        p_chars = []
        for part in range(3):
            if part > 0:
                p_chars.append("*")
            seed, r = next_random(seed)
            plen = r % 4
            for _j in range(plen):
                seed, r = next_random(seed)
                p_chars.append("abc"[r % 3])
        got = shortest_matching_substring("".join(s_chars), "".join(p_chars))
        check = fold_check(check, got)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
