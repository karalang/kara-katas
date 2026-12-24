#!/usr/bin/env python3
# LeetCode #2473 bench -- Python: the star arm (one
# multi-source Dijkstra seeded at every city's apple
# price, roads priced (k + 1) times their cost) on 300
# random cases from the LCG at the constraint limits:
# 1000 cities, 2000 road attempts (self-loops skipped,
# repeats allowed), road costs and apple prices
# 1..32768 (the LCG output range, shifted by one),
# k 1..100.

import heapq


def min_cost(n, roads, apple_cost, k):
    adj = [[] for _ in range(n)]
    for a, b, w in roads:
        adj[a - 1].append((b - 1, w))
        adj[b - 1].append((a - 1, w))
    answer = list(apple_cost)
    heap = [(answer[i], i) for i in range(n)]
    heapq.heapify(heap)
    while heap:
        d, u = heapq.heappop(heap)
        if d == answer[u]:
            for v, w in adj[u]:
                nd = d + (k + 1) * w
                if nd < answer[v]:
                    answer[v] = nd
                    heapq.heappush(heap, (nd, v))
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2473
    check = 0
    for _ in range(300):
        n = 1000
        roads = []
        for _ in range(2000):
            seed, r = next_random(seed)
            a = 1 + r % n
            seed, r = next_random(seed)
            b = 1 + r % n
            seed, r = next_random(seed)
            w = 1 + r
            if a != b:
                roads.append([a, b, w])
        apple_cost = []
        for _ in range(n):
            seed, r = next_random(seed)
            apple_cost.append(1 + r)
        seed, r = next_random(seed)
        k = 1 + r % 100
        for got in min_cost(n, roads, apple_cost, k):
            check = (check * 131 + got) % 1000000007
    print(f"300 random cases: checksum {check}")


if __name__ == "__main__":
    main()
