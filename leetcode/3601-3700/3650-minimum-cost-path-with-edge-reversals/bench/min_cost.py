#!/usr/bin/env python3
# Bench for LeetCode #3650: the star
# arm on 120 cases generated in the
# loop. Each case has n = 1000 nodes
# and m = 6999 edges drawn from the
# LCG seeded 3650 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing
# across cases. First a chain of 999
# edges (i, i + 1) of weight 10, which
# alone would cost 9990. Then 6000
# random edges spanning forward: u
# uniform in 0..949, span uniform in
# 1..50, v = u + span. Half point
# forward, u -> v with weight
# max(1, 10 * span - draw % 30); half
# point backward, v -> u with weight
# max(1, 5 * span - draw % 15), so the
# cheap way along them is the reversal
# u -> v at twice the weight. Either
# way a random edge undercuts the chain
# over its span by a little, never by
# enough to settle the destination
# early: labels sweep essentially the
# whole graph, forward traversals and
# reversals competing for every label,
# and answers land near 5900.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans + 2) %
# 1000000007 and prints "120 cases:
# checksum N".

import heapq


def min_cost(n, edges):
    if n < 1:
        return -1
    if n == 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, 2 * w))
    dist = [4000000000] * n
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        d, u = heapq.heappop(queue)
        if d != dist[u]:
            continue
        if u == n - 1:
            return d
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(queue, (d + w, v))
    return -1


def main():
    state = 3650
    check = 0
    for _case in range(120):
        edges = []
        for i in range(999):
            edges.append([i, i + 1, 10])
        for _e in range(6000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            u = (state // 65536) % 950
            state = (state * 1103515245
                     + 12345) % 2147483648
            span = 1 + (state // 65536) % 50
            v = u + span
            state = (state * 1103515245
                     + 12345) % 2147483648
            kind = (state // 65536) % 2
            state = (state * 1103515245
                     + 12345) % 2147483648
            jit = state // 65536
            if kind == 0:
                w = 10 * span - jit % 30
                if w < 1:
                    w = 1
                edges.append([u, v, w])
            else:
                w = 5 * span - jit % 15
                if w < 1:
                    w = 1
                edges.append([v, u, w])
        ans = min_cost(1000, edges)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
