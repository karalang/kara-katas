#!/usr/bin/env python3
# LeetCode #3504 bench -- Python: the star arm
# (Manacher start/end tables plus the two-row
# matching DP) on 150 random string pairs of
# length 300 over 'a'..'d' from the LCG (seed
# 3504: the 300 letters of s, then the 300 of
# t, per case). Generation is inside the timed
# region. The checksum folds in every answer.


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
        si = s[i] if i < n else None
        for j in range(m + 1):
            k = prev[j - 1] + 1 if si is not None and j > 0 and si == t[j - 1] else 0
            cur[j] = k
            middle = starts[i + k]
            if ends[j - k] > middle:
                middle = ends[j - k]
            if 2 * k + middle > best:
                best = 2 * k + middle
        prev = cur
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3504
    check = 0
    for _case in range(150):
        chars = []
        for _i in range(300):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % 4))
        s = "".join(chars)
        chars = []
        for _i in range(300):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % 4))
        t = "".join(chars)
        check = (check * 131 + longest_palindrome(s, t)) % 1000000007
    print(f"150 random cases: checksum {check}")


if __name__ == "__main__":
    main()
