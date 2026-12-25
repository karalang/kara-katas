#!/usr/bin/env python3
# LeetCode #3608: Minimum Time for
# K Connected Components -- Python
# mirror of the star arm. Run time
# backwards: start with no edges
# (n components) and add edges in
# decreasing time, one equal-time
# group at a time, tracking the
# component count with union-find.
# Just before a group of time T is
# added the graph is the edges with
# time > T, which removing time
# <= T leaves; the first group
# whose addition drops the count
# below k names the answer T, and
# if no group does, the answer is
# 0. k <= 1 answers 0, k above n
# is treated as n, and self-loops
# and out-of-range endpoints are
# ignored. The output is
# byte-identical to the Kara arms.


def min_time(n, edges, k):
    if n <= 0 or k <= 1:
        return 0
    target = min(k, n)
    clean = [[u, v, t] for u, v, t in edges
             if 0 <= u < n and 0 <= v < n
             and u != v]
    clean.sort(key=lambda e: -e[2])
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    comps = n
    i = 0
    while i < len(clean):
        t = clean[i][2]
        j = i
        while j < len(clean) \
                and clean[j][2] == t:
            ru = find(clean[j][0])
            rv = find(clean[j][1])
            if ru != rv:
                if size[ru] < size[rv]:
                    parent[ru] = rv
                    size[rv] += size[ru]
                else:
                    parent[rv] = ru
                    size[ru] += size[rv]
                comps -= 1
            j += 1
        i = j
        if comps < target:
            return max(t, 0)
    return 0


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    edges = []
    for i in range(9):
        for j in range(i + 1, 9):
            if (i * i + j * 3 + t) % 3 != 0:
                edges.append(
                    [i, j, 1 + (i * 7 + j * 11
                                + t * 5) % 20])
    return 9, edges, 1 + t % 9


def random_case(rng):
    n = 1 + rng.next() % 9
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.next() % 2 == 0:
                edges.append(
                    [i, j, 1 + rng.next() % 10])
    k = 1 + rng.next() % n
    return n, edges, k


def main():
    cases = [
        (2, [[0, 1, 3]], 2),
        (3, [[0, 1, 2], [1, 2, 4]], 3),
        (3, [[0, 2, 5]], 2),
        (1, [], 1),
        (2, [], 2),
        (2, [[0, 1, 7]], 1),
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 5]], 2),
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 5]], 3),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 2),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 3),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 4),
        (4, [[0, 1, 10], [2, 3, 1]], 2),
        (4, [[0, 1, 10], [2, 3, 1]], 3),
        (4, [[0, 1, 10], [2, 3, 1]], 4),
        (4, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 9]], 2),
        (4, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 9]], 3),
        (4, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 9]], 4),
        (5, [[0, 1, 5], [0, 2, 4], [0, 3, 3], [0, 4, 2]], 3),
        (3, [[0, 1, 1000000000], [1, 2, 999999999]], 2),
        (3, [[0, 1, 1000000000], [1, 2, 999999999]], 3),
        (4, [[0, 1, 6], [1, 2, 6], [0, 2, 1]], 2),
        (4, [[0, 1, 6], [1, 2, 6], [0, 2, 1]], 3),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3, 5, 2], [2, 3, 5]], 2),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3, 5, 2], [2, 3, 5]], 4),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3, 5, 2], [2, 3, 5]], 6),
        (3, [[0, 1, 1], [1, 2, 100], [0, 2, 50]], 2),
        (3, [[0, 1, 1], [1, 2, 100], [0, 2, 50]], 3),
        (2, [[0, 1, 1]], 2),
        (5, [], 5),
        (5, [[0, 1, 7], [1, 2, 7], [2, 3, 7], [3, 4, 7]], 2),
        (5, [[0, 1, 7], [1, 2, 7], [2, 3, 7], [3, 4, 7]], 5),
        (4, [[0, 1, 3], [2, 3, 3]], 3),
        (4, [[0, 1, 3], [2, 3, 4]], 3)
    ]
    print(" ".join(str(min_time(n, e, k))
                   for n, e, k in cases))
    big = 0
    for t in range(200):
        n, e, k = big_case(t)
        big = fold(big, min_time(n, e, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3608)
    check = 0
    for _ in range(1000):
        n, e, k = random_case(rng)
        check = fold(check, min_time(n, e, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
