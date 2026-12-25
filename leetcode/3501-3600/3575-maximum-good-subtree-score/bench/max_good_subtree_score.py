#!/usr/bin/env python3
# Bench for LeetCode #3575: the star arm on
# 40 cases of n = 500, generated in the loop
# from the LCG (seed 3575, continuing across
# cases): each value combines two draws as 1
# + (hi * 32768 + lo) % 10000, then par[i]
# is one draw modulo i, a random recursive
# tree. Values are capped at four digits on
# purpose: near 10^9 almost every value has
# a repeated digit or a nine-digit mask, the
# DP maps stay under a dozen entries, and
# the bench would measure generation rather
# than merging; at four digits the maps grow
# to several hundred entries and the small-
# to-large merges do the work. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + got %
# 1000000007) % 1000000007 and prints "40
# cases: checksum N".


import sys

sys.setrecursionlimit(10000)


def digit_mask(v):
    m = 0
    while v > 0:
        d = v % 10
        if (m >> d) & 1 == 1:
            return -1
        m |= 1 << d
        v //= 10
    return m


def merge_maps(base, other):
    snap = list(base.items())
    others = list(other.items())
    for m1, s1 in snap:
        for m2, s2 in others:
            if m1 & m2 == 0:
                nm = m1 | m2
                ns = s1 + s2
                if ns > base.get(nm, -1):
                    base[nm] = ns


def max_good_subtree_score(vals, par):
    n = len(vals)
    ch = [[] for _ in range(n)]
    for i in range(1, n):
        ch[par[i]].append(i)
    total = 0

    def dfs(u):
        nonlocal total
        base = {0: 0}
        have = False
        for c in ch[u]:
            child = dfs(c)
            if not have:
                base = child
                have = True
            elif len(child) > len(base):
                small = base
                base = child
                merge_maps(base, small)
            else:
                merge_maps(base, child)
        m = digit_mask(vals[u])
        if m >= 0:
            for m1, s1 in list(base.items()):
                if m1 & m == 0:
                    nm = m1 | m
                    ns = s1 + vals[u]
                    if ns > base.get(nm, -1):
                        base[nm] = ns
        total = (total + max(base.values())) % 1000000007
        return base

    dfs(0)
    return total


def main():
    seed = 3575
    check = 0
    for _case in range(40):
        vals = []
        for _i in range(500):
            seed = (seed * 1103515245 + 12345) % 2147483648
            hi = seed // 65536
            seed = (seed * 1103515245 + 12345) % 2147483648
            lo = seed // 65536
            vals.append(1 + (hi * 32768 + lo) % 10000)
        par = [-1]
        for i in range(1, 500):
            seed = (seed * 1103515245 + 12345) % 2147483648
            par.append((seed // 65536) % i)
        got = max_good_subtree_score(vals, par)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
