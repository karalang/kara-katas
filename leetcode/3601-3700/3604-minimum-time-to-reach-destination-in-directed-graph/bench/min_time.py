#!/usr/bin/env python3
# Bench for LeetCode #3604: the star
# arm on 120 cases generated in the
# loop. Each case has n = 1000 nodes
# and m = 6999 edges drawn from the
# LCG seeded 3604 -- state = (state *
# 1103515245 + 12345) % 2147483648,
# draw = state / 65536 -- continuing
# across cases. First a chain of 999
# edges (i, i + 1) with window [4i,
# 4i + 3], which the traveller rides
# arriving at node i at time 4i - 3
# and at the destination at 3993.
# Then 6000 random edges: u uniform in
# 0..999, v = (u + 1 + draw % 999) %
# 1000 so v != u, window start max(0,
# 4v - 10 + draw % 8) and end start +
# draw % 64. Windows open in node
# order, a little before the chain
# reaches their head, so earliest
# arrivals sweep essentially the whole
# graph before the destination settles
# and the random edges compete with
# the chain for every label.
# Generation is inside the timed
# region for every implementation.
# The sink folds every answer as
# check = (check * 131 + ans + 2) %
# 1000000007 and prints "120 cases:
# checksum N".

import heapq


def min_time(n, edges):
    if n < 1:
        return -1
    if n == 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v, start, end in edges:
        adj[u].append((v, start, end))
    dist = [4000000000] * n
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        t, u = heapq.heappop(queue)
        if t != dist[u]:
            continue
        if u == n - 1:
            return t
        for v, start, end in adj[u]:
            depart = max(t, start)
            if depart <= end \
                    and depart + 1 < dist[v]:
                dist[v] = depart + 1
                heapq.heappush(
                    queue, (depart + 1, v))
    return -1


def main():
    state = 3604
    check = 0
    for _case in range(120):
        edges = []
        for i in range(999):
            edges.append([i, i + 1,
                          4 * i, 4 * i + 3])
        for _e in range(6000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            u = (state // 65536) % 1000
            state = (state * 1103515245
                     + 12345) % 2147483648
            v = (u + 1
                 + (state // 65536) % 999) % 1000
            state = (state * 1103515245
                     + 12345) % 2147483648
            raw = 4 * v - 10 \
                + (state // 65536) % 8
            start = 0 if raw < 0 else raw
            state = (state * 1103515245
                     + 12345) % 2147483648
            end = start + (state // 65536) % 64
            edges.append([u, v, start, end])
        ans = min_time(1000, edges)
        check = (check * 131 + ans + 2) \
            % 1000000007
    print(f"120 cases: checksum {check}")


if __name__ == "__main__":
    main()
