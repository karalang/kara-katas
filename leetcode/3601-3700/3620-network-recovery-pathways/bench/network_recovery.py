#!/usr/bin/env python3
# Bench for LeetCode #3620: the star
# arm on 20 queries, each a DAG of n =
# 50000 nodes (the constraint ceiling)
# and m = 100000 edges (the constraint
# ceiling) generated in the loop from
# the LCG seeded 3620 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536 --
# continuing across queries. A draw is
# only 15 bits, so node indices and
# costs use a wide draw, draw * 32768
# + draw. Per query: each intermediate
# node is offline when draw % 10 == 0;
# the chain edges i -> i + 1 for i in
# 0..n-2 with cost wide % 10^9; then
# random forward edges u -> v (u =
# wide % (n - 1), v = u + 1 + wide %
# (n - 1 - u), cost wide % 10^9) until
# there are 100000 edges. The budget
# is fixed at k = 10^12. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 +
# ans) % 1000000007 (modulus added
# back for a -1 answer) and prints "20
# cases: checksum N".


def valid(edges, online, k):
    n = len(online)
    if n < 2 or k < 0 or not online[0] \
            or not online[n - 1]:
        return False
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for e in edges:
        if len(e) != 3:
            return False
        u, v, c = e
        if not (0 <= u < n and 0 <= v < n) \
                or u == v or c < 0:
            return False
        adj[u].append(v)
        indeg[v] += 1
    stack = [i for i in range(n)
             if indeg[i] == 0]
    seen = 0
    while stack:
        u = stack.pop()
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    return seen == n


def usable_adj(edges, online):
    n = len(online)
    adj = [[] for _ in range(n)]
    for u, v, c in edges:
        if (u == 0 or online[u]) and \
                (v == n - 1 or online[v]):
            adj[u].append((v, c))
    return adj


def feasible(adj, topo, x, k):
    n = len(topo)
    inf = 4000000000000000000
    dist = [inf] * n
    dist[0] = 0
    for u in topo:
        if dist[u] <= k:
            for v, c in adj[u]:
                if c >= x and c <= k - dist[u] \
                        and dist[u] + c < dist[v]:
                    dist[v] = dist[u] + c
    return dist[n - 1] <= k


def network_recovery(edges, online, k):
    if not valid(edges, online, k):
        return -1
    n = len(online)
    adj = usable_adj(edges, online)
    indeg = [0] * n
    costs = []
    for u in range(n):
        for v, c in adj[u]:
            indeg[v] += 1
            costs.append(c)
    stack = [i for i in range(n)
             if indeg[i] == 0]
    topo = []
    while stack:
        u = stack.pop()
        topo.append(u)
        for v, c in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    costs = sorted(set(costs))
    lo, hi, ans = 0, len(costs) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if feasible(adj, topo, costs[mid], k):
            ans = costs[mid]
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


def fold(check, got):
    return ((check * 131 + got) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


    def wide(self):
        return self.next() * 32768 + self.next()


def main():
    rng = Lcg(3620)
    check = 0
    for _q in range(20):
        online = [True] + [rng.next() % 10 != 0
                           for _ in range(49998)] \
            + [True]
        edges = [[i, i + 1,
                  rng.wide() % 1000000000]
                 for i in range(49999)]
        while len(edges) < 100000:
            u = rng.wide() % 49999
            v = u + 1 + rng.wide() % (49999 - u)
            c = rng.wide() % 1000000000
            edges.append([u, v, c])
        ans = network_recovery(
            edges, online, 1000000000000)
        check = fold(check, ans)
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
