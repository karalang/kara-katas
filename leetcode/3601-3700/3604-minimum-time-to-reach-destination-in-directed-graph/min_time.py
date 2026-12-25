#!/usr/bin/env python3
# LeetCode #3604: Minimum Time to
# Reach Destination in Directed Graph
# -- Python mirror of the star arm.
# Dijkstra over earliest arrival
# labels: departing an edge at
# max(t, start), when that is at most
# end, arrives one unit later, and
# waiting makes that arrival a
# non-decreasing function of t, so a
# min-first priority queue settles
# labels in order and the first pop of
# node n - 1 is the answer. Node 0 is
# already the destination when n = 1;
# n < 1 answers -1. The output is
# byte-identical to the Kara arms.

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
                start = (i * 7 + j * 11
                         + t * 5) % 9
                end = start + (i + j + t) % 3
                edges.append([i, j, start, end])
    return n, edges


def random_case(rng):
    n = 2 + rng.next() % 6
    edges = []
    for i in range(n):
        for j in range(n):
            if i != j and rng.next() % 100 < 30:
                start = rng.next() % 8
                end = start + rng.next() % 4
                edges.append([i, j, start, end])
    return n, edges


def main():
    cases = [
        (3, [[0, 1, 0, 1], [1, 2, 2, 5]]),
        (4, [[0, 1, 0, 3], [1, 3, 7, 8],
             [0, 2, 1, 5], [2, 3, 4, 7]]),
        (3, [[1, 0, 1, 3], [1, 2, 3, 5]]),
        (1, []),
        (2, [[0, 1, 0, 0]]),
        (2, [[0, 1, 5, 5]]),
        (3, [[0, 1, 2, 2], [1, 2, 0, 1]]),
        (3, [[0, 2, 10, 10], [0, 1, 0, 0],
             [1, 2, 1, 1]]),
        (3, [[0, 2, 3, 3], [0, 1, 0, 5],
             [1, 2, 5, 9]]),
        (3, [[0, 1, 0, 0], [1, 2, 1, 1]]),
        (3, [[0, 1, 1, 1], [1, 2, 1, 1]]),
        (2, [[0, 1, 7, 9], [0, 1, 2, 3]]),
        (3, [[0, 1, 0, 0], [1, 0, 1, 1],
             [0, 2, 5, 5], [1, 2, 2, 2]]),
        (4, [[0, 1, 0, 10], [1, 2, 0, 10]]),
        (2, [[1, 0, 0, 10]]),
        (2, [[0, 1, 1000000000,
              1000000000]]),
        (4, [[0, 1, 0, 0], [1, 2, 5, 5],
             [2, 3, 9, 9]]),
        (4, [[0, 1, 0, 0], [1, 3, 100, 100],
             [0, 2, 0, 0], [2, 3, 1, 50]]),
        (3, [[0, 1, 0, 10], [1, 2, 0, 0]]),
        (3, [[0, 1, 3, 3], [1, 2, 0, 10],
             [0, 1, 0, 0]]),
        (5, [[0, 1, 0, 0], [1, 2, 1, 1],
             [2, 3, 2, 2], [3, 4, 3, 3]]),
        (3, [[0, 1, 2, 2], [1, 2, 0, 100]]),
    ]
    print(" ".join(str(min_time(n, e))
                   for n, e in cases))
    big = 0
    for t in range(200):
        n, e = big_case(t)
        big = fold(big, min_time(n, e))
    print(f"big case: checksum {big}")
    rng = Lcg(3604)
    check = 0
    for _ in range(1000):
        n, e = random_case(rng)
        check = fold(check, min_time(n, e))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
