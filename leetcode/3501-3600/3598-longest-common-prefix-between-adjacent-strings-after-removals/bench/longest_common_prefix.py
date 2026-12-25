#!/usr/bin/env python3
# Bench for LeetCode #3598: the star arm
# (prefix/suffix maxima of the adjacent
# LCPs plus the bridge pair) on 4000 cases
# generated in the loop. Each case draws
# from the LCG seeded 3598 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 -- first
# n uniform in 48..79, then a 24-letter
# base over 'a'..'d'; each word is a prefix
# of the base truncated to 8..23 letters
# plus a random suffix of 4..15 letters
# over 'a'..'d', so adjacent and bridge
# pairs share long prefixes and the LCP
# scans do real work. Generation is inside
# the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + ans + 1)
# % 1000000007 and prints "4000 cases:
# checksum N".


def lcp_len(a, b):
    k = 0
    while k < len(a) and k < len(b) \
            and a[k] == b[k]:
        k += 1
    return k


def longest_common_prefix(words):
    n = len(words)
    if n <= 1:
        return [0] * n
    m = n - 1
    adj = [lcp_len(words[i], words[i + 1])
           for i in range(m)]
    pref = [0] * m
    cur = 0
    for i in range(m):
        cur = max(cur, adj[i])
        pref[i] = cur
    suff = [0] * m
    cur = 0
    for i in range(m - 1, -1, -1):
        cur = max(cur, adj[i])
        suff[i] = cur
    ans = [0] * n
    for i in range(n):
        best = 0
        if i >= 2:
            best = max(best, pref[i - 2])
        if i + 1 < m:
            best = max(best, suff[i + 1])
        if 0 < i < n - 1:
            best = max(best, lcp_len(
                words[i - 1], words[i + 1]))
        ans[i] = best
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3598)
    check = 0
    for _case in range(4000):
        n = 48 + rng.next() % 32
        base = "".join(chr(97 + rng.next() % 4)
                       for _ in range(24))
        words = []
        for _i in range(n):
            plen = 8 + rng.next() % 16
            slen = 4 + rng.next() % 12
            suffix = "".join(
                chr(97 + rng.next() % 4)
                for _ in range(slen))
            words.append(base[:plen] + suffix)
        for ans in longest_common_prefix(words):
            check = (check * 131 + ans + 1) \
                % 1000000007
    print(f"4000 cases: checksum {check}")


if __name__ == "__main__":
    main()
