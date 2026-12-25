#!/usr/bin/env python3
# LeetCode #3613: Minimize Maximum
# Component Cost -- Python mirror
# of the star arm. Kruskal: sort
# the edges by weight and union
# cheapest first, stopping when k
# components remain; the answer is
# the weight of the last union
# made, and 0 when k >= n. k below
# 1 is treated as 1, self-loops
# and out-of-range endpoints are
# ignored, and a disconnected
# graph that cannot reach k
# components answers its largest
# edge weight. The output is byte-
# identical to the Kara arms.

def min_cost(n, edges, k):
    if n <= 0 or k >= n:
        return 0
    target = max(k, 1)
    clean = [[u, v, w] for u, v, w in edges
             if 0 <= u < n and 0 <= v < n
             and u != v]
    max_w = max((w for _, _, w in clean),
                default=0)
    clean.sort(key=lambda e: e[2])
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    comps = n
    ans = 0
    for u, v, w in clean:
        if comps <= target:
            break
        ru, rv = find(u), find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                parent[ru] = rv
                size[rv] += size[ru]
            else:
                parent[rv] = ru
                size[ru] += size[rv]
            comps -= 1
            ans = w
    if comps > target:
        return max_w
    return ans


def fold(check, ans):
    return (check * 131 + ans + 1) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(rng, n, wmod):
    edges = []
    for i in range(1, n):
        parent = rng.next() % i
        w = 1 + rng.next() % wmod
        edges.append([i, parent, w])
    extra = rng.next() % 5
    for _ in range(extra):
        u = rng.next() % n
        v = rng.next() % n
        w = 1 + rng.next() % wmod
        if u != v:
            edges.append([u, v, w])
    k = 1 + rng.next() % n
    return n, edges, k


def big_case(rng):
    return gen_case(rng, 9, 1000000)


def random_case(rng):
    n = 1 + rng.next() % 9
    return gen_case(rng, n, 10)


def main():
    cases = [
        (5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 2),
        (4, [[0, 1, 5], [1, 2, 5], [2, 3, 5]], 1),
        (1, [], 1),
        (2, [[0, 1, 7]], 2),
        (2, [[0, 1, 7]], 1),
        (3, [[0, 1, 1], [1, 2, 100], [0, 2, 50]], 2),
        (3, [[0, 1, 1], [1, 2, 100], [0, 2, 50]], 1),
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 5]], 2),
        (3, [[0, 1, 5], [1, 2, 5], [0, 2, 5]], 3),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 2),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 3),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 4),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 1),
        (5, [[0, 1, 5], [0, 2, 4], [0, 3, 3], [0, 4, 2]], 3),
        (5, [[0, 1, 5], [0, 2, 4], [0, 3, 3], [0, 4, 2]], 2),
        (5, [[0, 1, 5], [0, 2, 4], [0, 3, 3], [0, 4, 2]], 5),
        (4, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 9]], 2),
        (4, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [0, 2, 9]], 1),
        (3, [[0, 1, 1000000], [1, 2, 999999]], 2),
        (3, [[0, 1, 1000000], [1, 2, 999999]], 1),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3,
         5, 2], [2, 3, 5]], 2),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3,
         5, 2], [2, 3, 5]], 3),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3,
         5, 2], [2, 3, 5]], 4),
        (6, [[0, 1, 8], [1, 2, 8], [0, 2, 8], [3, 4, 2], [4, 5, 2], [3,
         5, 2], [2, 3, 5]], 6),
        (2, [[0, 1, 3], [0, 1, 9]], 1),
        (5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 1),
        (5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 3),
        (5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 5),
        (4, [[0, 1, 7], [1, 2, 7], [2, 3, 7]], 2),
        (4, [[0, 1, 7], [1, 2, 7], [2, 3, 7]], 4),
        (3, [[0, 1, 2], [1, 2, 2], [0, 2, 2]], 2),
        (6, [[0, 1, 10], [1, 2, 1], [2, 3, 10], [3, 4, 1], [4, 5, 10]],
         3),
        (6, [[0, 1, 10], [1, 2, 1], [2, 3, 10], [3, 4, 1], [4, 5, 10]],
         5),
    ]
    print(" ".join(str(min_cost(n, e, k))
                   for n, e, k in cases))
    rng = Lcg(3613)
    big = 0
    for _ in range(200):
        n, e, k = big_case(rng)
        big = fold(big, min_cost(n, e, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3613)
    check = 0
    for _ in range(1000):
        n, e, k = random_case(rng)
        check = fold(check, min_cost(n, e, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
