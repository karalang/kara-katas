#!/usr/bin/env python3
# LeetCode #3600: Maximize Spanning
# Tree Stability with Upgrades --
# Python mirror of the star arm.
# Binary-search the threshold lim and
# test it with union-find in three
# passes: must edges first (weaker
# than lim, or a must cycle, is
# infeasible), then optional edges
# with s >= lim for free, then
# optional edges with s < lim <= 2s
# at one upgrade per merge, at most
# k merges. The search runs from 1 to
# the weakest must strength when a
# must edge exists, else twice the
# strongest optional strength. Inputs
# below the constraint floor answer
# -1. The output is byte-identical to
# the Kara arms.


def max_stability(n, edges, k):
    if n < 2 or k < 0 or not edges:
        return -1
    must = [e for e in edges if e[3] == 1]
    if must:
        hi = min(e[2] for e in must)
    else:
        hi = 2 * max(e[2] for e in edges)

    def feasible(lim):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        unions = 0
        for u, v, s, m in edges:
            if m == 1:
                if s < lim:
                    return False
                ru, rv = find(u), find(v)
                if ru == rv:
                    return False
                parent[ru] = rv
                unions += 1
        for u, v, s, m in edges:
            if m != 1 and s >= lim:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    unions += 1
        used = 0
        for u, v, s, m in edges:
            if m != 1 and s < lim <= 2 * s:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    unions += 1
                    used += 1
                    if used > k:
                        return False
        return unions == n - 1

    lo, ans = 1, -1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if feasible(mid):
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


def fold(check, ans):
    return (check * 131 + ans + 2) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 6
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if (i + j + t) % 4 != 0:
                s = 1 + (i * 7 + j * 11
                         + t * 5) % 9
                must = 1 if (i * 2 + j + t) % 7 == 0 else 0
                edges.append([i, j, s, must])
    return n, edges, t % 4


def random_case(rng):
    n = 2 + rng.next() % 6
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.next() % 100 < 45:
                s = 1 + rng.next() % 8
                must = 1 if rng.next() % 4 == 0 else 0
                edges.append([i, j, s, must])
    k = rng.next() % (n + 1)
    return n, edges, k


def main():
    cases = [
        (3, [[0, 1, 2, 1], [1, 2, 3, 0]], 1),
        (3, [[0, 1, 4, 0], [1, 2, 3, 0],
             [0, 2, 1, 0]], 2),
        (3, [[0, 1, 1, 1], [1, 2, 1, 1],
             [2, 0, 1, 1]], 0),
        (2, [[0, 1, 5, 0]], 0),
        (2, [[0, 1, 5, 0]], 1),
        (2, [[0, 1, 5, 1]], 1),
        (2, [], 0),
        (4, [[0, 1, 7, 1], [1, 2, 3, 0],
             [2, 3, 4, 0]], 1),
        (4, [[0, 1, 7, 1], [1, 2, 3, 0],
             [2, 3, 4, 0]], 2),
        (4, [[0, 1, 7, 1], [1, 2, 3, 0],
             [2, 3, 4, 0]], 0),
        (4, [[0, 1, 1, 0], [1, 2, 100, 0],
             [2, 3, 100, 0], [3, 0, 100, 0]], 0),
        (4, [[0, 1, 1, 0], [1, 2, 2, 0],
             [2, 3, 3, 0], [3, 0, 4, 0]], 1),
        (4, [[0, 1, 5, 0], [1, 2, 5, 0],
             [2, 0, 5, 0]], 3),
        (4, [[0, 1, 5, 1], [1, 2, 5, 1],
             [2, 0, 5, 1], [2, 3, 9, 0]], 1),
        (4, [[0, 1, 8, 1], [2, 3, 9, 1],
             [1, 2, 3, 0], [0, 3, 4, 0]], 1),
        (4, [[0, 1, 8, 1], [2, 3, 9, 1],
             [1, 2, 3, 0], [0, 3, 4, 0]], 0),
        (3, [[0, 1, 4, 0], [1, 2, 3, 0],
             [0, 2, 1, 0]], 3),
        (2, [[0, 1, 100000, 0]], 1),
        (3, [[0, 1, 100000, 1],
             [1, 2, 100000, 0]], 1),
        (3, [[0, 1, 5, 0], [1, 2, 5, 0],
             [0, 2, 1, 0]], 1),
        (4, [[0, 1, 2, 0], [1, 2, 3, 0],
             [2, 3, 100, 0]], 1),
    ]
    print(" ".join(str(max_stability(n, e, k))
                   for n, e, k in cases))
    big = 0
    for t in range(200):
        n, e, k = big_case(t)
        big = fold(big, max_stability(n, e, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3600)
    check = 0
    for _ in range(1000):
        n, e, k = random_case(rng)
        check = fold(check,
                     max_stability(n, e, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
