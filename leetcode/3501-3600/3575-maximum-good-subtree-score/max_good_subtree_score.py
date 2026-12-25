#!/usr/bin/env python3
# LeetCode #3575: Maximum Good Subtree Score
# -- Python mirror of the star arm: one
# depth-first pass returning, for each
# subtree, a dict from digit mask to the
# best sum of a good subset of that subtree
# using exactly those digits, merging
# children small-to-large (largest child
# dict as base, disjoint mask pairs combined
# from a snapshot), then offering the node's
# own value. Scores are summed modulo
# 1000000007. The output is byte-identical
# to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 8
    vals = [1 + rng.next() % 99 for _ in range(n)]
    par = [-1] + [rng.next() % i for i in range(1, n)]
    return vals, par


def main():
    cases = [
        ([2, 3], [-1, 0]),
        ([1, 5, 2], [-1, 0, 0]),
        ([34, 1, 2], [-1, 0, 1]),
        ([3, 22, 5], [-1, 0, 1]),
        ([22], [-1]),
        ([10], [-1]),
        ([101], [-1]),
        ([12, 34], [-1, 0]),
        ([12, 23], [-1, 0]),
        ([1, 2, 3, 4], [-1, 0, 0, 0]),
        ([5, 5, 5], [-1, 0, 1]),
        ([1000000000], [-1]),
        ([123456789], [-1]),
        ([20, 3], [-1, 0]),
        ([11, 22, 33], [-1, 0, 1]),
        ([19, 28, 37, 46], [-1, 0, 0, 0]),
    ]
    shown = [max_good_subtree_score(vals, par)
             for vals, par in cases]
    print(" ".join(str(x) for x in shown))
    pick = [3, 12, 22, 34]
    par = [-1, 0, 0, 1, 2]
    big = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    for e in range(4):
                        vals = [pick[a], pick[b], pick[c],
                                pick[d], pick[e]]
                        big = fold_check(
                            big,
                            max_good_subtree_score(vals, par))
    print(f"big case: checksum {big}")
    rng = Lcg(3575)
    check = 0
    for _ in range(1000):
        vals, par = random_case(rng)
        check = fold_check(check,
                           max_good_subtree_score(vals, par))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
