#!/usr/bin/env python3
# LeetCode #3620: Network Recovery
# Pathways -- Python mirror of the
# star arm. A path from 0 to n - 1 is
# valid when every intermediate node
# is online and the total edge cost is
# at most k; its score is the cheapest
# edge on it. Return the largest score
# over all valid paths, or -1 when
# there is none.
#
# The answer is always some edge's
# cost and feasibility is monotone in
# a threshold x (keeping only edges
# with cost >= x, a larger x only
# removes edges), so binary-search the
# sorted distinct costs for the
# largest x whose cheapest valid total
# is at most k; that cheapest total is
# one relaxation pass in topological
# order of the usable graph (edges
# touching an offline intermediate
# dropped), distances capped at k.
# Degenerate inputs answer -1, as in
# the Kara arms. Output is byte-
# identical to the Kara harness.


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


def random_case(rng):
    n = 2 + rng.next() % 7
    online = [True] + [rng.next() % 4 != 0
                       for _ in range(1, n - 1)] \
        + [True]
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if rng.next() % 2 == 0:
                edges.append([u, v,
                              rng.next() % 12])
    return edges, online, rng.next() % 25


def big_case(t):
    n = 3 + t % 10
    online = [i == 0 or i == n - 1
              or (i * 7 + t) % 5 != 0
              for i in range(n)]
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if (u * 13 + v * 29 + t * 7) % 3 == 0:
                edges.append(
                    [u, v,
                     (u * 31 + v * 17 + t * 11)
                     % 20])
    return edges, online, (t * 13) % 40


def main():
    t, f = True, False
    cases = [
        ([[0, 1, 5], [1, 3, 10],
            [0, 2, 3], [2, 3, 4]],
            [t, t, t, t], 10),
        ([[0, 1, 7], [1, 4, 5],
            [0, 2, 6], [2, 3, 6],
            [3, 4, 2], [2, 4, 6]],
            [t, t, t, f, t], 12),
        ([[0, 1, 7]], [t, t], 7),
        ([[0, 1, 7]], [t, t], 6),
        ([], [t, t], 10),
        ([[0, 1, 0]], [t, t], 0),
        ([[0, 1, 0], [1, 2, 5]],
            [t, t, t], 5),
        ([[0, 1, 9], [1, 2, 9]],
            [t, f, t], 100),
        ([[0, 1, 9], [1, 2, 9],
            [0, 2, 4]], [t, f, t], 4),
        ([[0, 1, 100], [1, 3, 100],
            [0, 2, 1], [2, 3, 1]],
            [t, t, t, t], 150),
        ([[0, 1, 100], [1, 3, 100],
            [0, 2, 1], [2, 3, 1]],
            [t, t, t, t], 200),
        ([[0, 1, 5], [0, 2, 5],
            [1, 3, 5], [2, 3, 5]],
            [t, t, t, t], 10),
        ([[0, 1, 50], [1, 2, 3]],
            [t, t, t], 53),
        ([[0, 1, 5], [2, 3, 5]],
            [t, t, t, t], 100),
        ([[0, 1, 3], [0, 1, 9],
            [0, 1, 6]], [t, t], 9),
        ([[0, 1, 3], [0, 1, 9],
            [0, 1, 6]], [t, t], 6),
        ([[0, 1, 1000000000],
            [1, 2, 1000000000]],
            [t, t, t], 2000000000),
        ([[0, 1, 1000000000],
            [1, 2, 1000000000]],
            [t, t, t], 50000000000000),
        ([[0, 1, 9], [1, 2, 7],
            [2, 3, 5], [3, 4, 3]],
            [t, t, t, t, t], 24),
        ([[0, 1, 2], [1, 2, 2],
            [0, 2, 8]], [t, t, t], 8),
        ([[0, 1, 2], [1, 2, 2],
            [0, 2, 8]], [t, t, t], 7),
        ([], [t], 0),
        ([[0, 1, 5]], [f, t], 5),
        ([[0, 1]], [t, t], 5),
        ([[0, 2, 5]], [t, t], 5),
        ([[0, 0, 5], [0, 1, 4]],
            [t, t], 5),
        ([[0, 1, -5]], [t, t], 5),
        ([[0, 1, 5]], [t, t], -1),
        ([], [], 0),
        ([[1, 2, 5], [0, 1, 5]],
            [t, t, t], 10),
        ([[0, 2, 4], [0, 1, 10],
            [1, 2, 10]], [t, t, t], 20),
    ]
    print(" ".join(
        str(network_recovery(e, o, k))
        for e, o, k in cases))
    big = 0
    for t_ in range(100):
        e, o, k = big_case(t_)
        big = fold(big,
                   network_recovery(e, o, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3620)
    check = 0
    for _case in range(1000):
        e, o, k = random_case(rng)
        check = fold(check,
                     network_recovery(e, o, k))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
