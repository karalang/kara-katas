#!/usr/bin/env python3
# LeetCode #3650: Minimum Cost Path
# with Edge Reversals -- Python mirror
# of the star arm. Every original edge
# u -> v of weight w offers two
# traversals: u -> v at cost w, and
# v -> u at cost 2 * w by reversing it
# at v. The once-per-node switch rule
# never binds an optimal walk: positive
# costs make some optimal walk a simple
# path, which departs each node at most
# once. So the answer is the ordinary
# shortest path in the augmented graph,
# settled by Dijkstra's algorithm with
# a min-first priority queue. Node 0 is
# already the destination when n = 1;
# n < 1 answers -1. The output is
# byte-identical to the Kara arms.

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
        for j in range(n):
            if i != j and (i * 3 + j * 5
                           + t) % 5 != 0:
                w = 1 + (i * 7 + j * 11
                         + t * 5) % 9
                edges.append([i, j, w])
    return n, edges


def random_case(rng):
    n = 2 + rng.next() % 6
    edges = []
    for i in range(n):
        for j in range(n):
            if i != j and rng.next() % 100 < 30:
                w = 1 + rng.next() % 20
                edges.append([i, j, w])
    return n, edges


def main():
    cases = [
        (4, [[0, 1, 3], [3, 1, 1],
             [2, 3, 4], [0, 2, 2]]),
        (4, [[0, 2, 1], [2, 1, 1],
             [1, 3, 1], [2, 3, 3]]),
        (1, []),
        (2, [[0, 1, 7]]),
        (2, [[1, 0, 7]]),
        (2, [[0, 0, 5]]),
        (3, [[0, 1, 1], [2, 1, 1],
             [0, 2, 100]]),
        (3, [[0, 1, 1], [2, 1, 10],
             [1, 2, 5]]),
        (4, [[0, 1, 1], [2, 1, 1],
             [3, 2, 1]]),
        (4, [[0, 1, 1], [2, 1, 1],
             [2, 3, 100], [1, 3, 50]]),
        (3, [[0, 1, 9], [0, 1, 4],
             [1, 2, 4]]),
        (3, [[0, 1, 1], [2, 1, 9],
             [2, 1, 3]]),
        (2, [[0, 0, 1], [0, 1, 6]]),
        (4, [[0, 1, 1], [2, 3, 1]]),
        (2, [[0, 1, 1000]]),
        (2, [[1, 0, 1000]]),
        (5, [[0, 1, 2], [1, 2, 2],
             [2, 3, 2], [3, 4, 2]]),
        (5, [[1, 0, 1], [2, 1, 1],
             [3, 2, 1], [4, 3, 1]]),
        (4, [[0, 1, 1], [1, 3, 100],
             [0, 2, 2], [2, 3, 2]]),
        (3, [[0, 1, 1], [1, 0, 1],
             [1, 2, 5], [0, 2, 10]]),
        (3, [[0, 1, 2], [2, 1, 3]]),
        (4, [[0, 1, 1], [3, 1, 5],
             [2, 1, 1], [2, 3, 1]]),
        (4, [[0, 3, 9], [0, 1, 2],
             [2, 1, 2], [2, 3, 2]]),
        (6, [[0, 1, 4], [1, 2, 4],
             [5, 2, 3], [0, 5, 50],
             [3, 5, 1], [0, 3, 20]]),
    ]
    print(" ".join(str(min_cost(n, e))
                   for n, e in cases))
    big = 0
    for t in range(200):
        n, e = big_case(t)
        big = fold(big, min_cost(n, e))
    print(f"big case: checksum {big}")
    rng = Lcg(3650)
    check = 0
    for _ in range(1000):
        n, e = random_case(rng)
        check = fold(check, min_cost(n, e))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
