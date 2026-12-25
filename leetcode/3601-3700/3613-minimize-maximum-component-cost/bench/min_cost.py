#!/usr/bin/env python3
# Bench for LeetCode #3613: the
# star arm on 100 cases generated
# in the loop. Each case is a
# connected graph on n = 2000
# nodes with m = 6000 edges drawn
# from the LCG seeded 3613 --
# state = (state * 1103515245 +
# 12345) % 2147483648, draw =
# state / 65536 -- continuing
# across cases. First k is drawn
# uniform in 1..n. Then a random
# spanning tree: node i (from 1)
# joins a uniform earlier node.
# Then extra edges with uniform
# endpoints (self-loops and
# duplicates allowed; the star arm
# ignores self-loops) until there
# are 6000 edges. Every weight is
# 1 + (draw * 32768 + draw) %
# 1000000, two draws, so weights
# lie in 1..1000000. Generation is
# inside the timed region for
# every implementation. The sink
# folds every answer as check =
# (check * 131 + ans + 1) %
# 1000000007 and prints "100
# cases: checksum N".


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


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536

    def weight(self):
        hi = self.next()
        lo = self.next()
        return 1 + (hi * 32768 + lo) % 1000000


def main():
    n = 2000
    m = 6000
    rng = Lcg(3613)
    check = 0
    for _case in range(100):
        k = 1 + rng.next() % n
        edges = []
        for i in range(1, n):
            parent = rng.next() % i
            edges.append([i, parent,
                          rng.weight()])
        while len(edges) < m:
            u = rng.next() % n
            v = rng.next() % n
            edges.append([u, v, rng.weight()])
        ans = min_cost(n, edges, k)
        check = (check * 131 + ans + 1) \
            % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
