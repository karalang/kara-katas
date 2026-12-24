#!/usr/bin/env python3
# LeetCode #2473: Minimum Cost to Buy Apples --
# Python mirror of the star arm: one multi-source Dijkstra
# for every start at once. Buying at city j from start i
# costs apple_cost[j] + (k + 1) * dist(i, j) -- the road
# prices once on the way out and k times on the way back
# -- so answer[i] is a shortest-path label with every city
# seeded at its own apple price and every road priced
# (k + 1) times its cost. Disconnected cities keep their
# own price.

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


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 7
    seed, r = next_random(seed)
    attempts = r % (2 * n + 1)
    roads = []
    for _ in range(attempts):
        seed, r = next_random(seed)
        a = 1 + r % n
        seed, r = next_random(seed)
        b = 1 + r % n
        seed, r = next_random(seed)
        w = 1 + r % 20
        if a != b:
            roads.append([a, b, w])
    apple_cost = []
    for _ in range(n):
        seed, r = next_random(seed)
        apple_cost.append(1 + r % 50)
    seed, r = next_random(seed)
    k = 1 + r % 5
    return seed, (n, roads, apple_cost, k)


def big_case():
    n = 150
    roads = [[i, i + 1, i % 9 + 1] for i in range(1, n)]
    roads += [[i, i + 7, 3] for i in range(1, n - 6)]
    apple_cost = [(i * 37) % 1000 + 1 for i in range(n)]
    return n, roads, apple_cost, 10


def main():
    shown = []
    shown += min_cost(4, [[1, 2, 4], [2, 3, 2], [2, 4, 5], [3, 4, 1], [1, 3, 4]], [56, 42, 102, 301], 2)
    shown += min_cost(3, [[1, 2, 5], [2, 3, 1], [3, 1, 2]], [2, 3, 1], 3)
    shown += min_cost(2, [[1, 2, 10]], [100, 1], 1)
    shown += min_cost(3, [[1, 2, 1]], [5, 6, 7], 100)
    shown += min_cost(1, [], [7], 5)
    shown += min_cost(2, [[1, 2, 3]], [10, 1], 100)
    shown += min_cost(4, [[1, 2, 1], [2, 3, 1], [3, 4, 1]], [100, 100, 100, 1], 1)
    shown += min_cost(2, [[1, 2, 100000]], [100000, 1], 100)
    shown += min_cost(3, [[1, 2, 1], [2, 3, 1], [1, 3, 1]], [5, 5, 5], 2)
    shown += min_cost(3, [[1, 2, 100], [1, 3, 1], [3, 2, 1]], [1000, 1, 1000], 1)
    print(" ".join(str(v) for v in shown))
    answer = min_cost(*big_case())
    check = 0
    total = 0
    for got in answer:
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"big n=150 chain+shortcuts: sum {total}, first {answer[0]}, last {answer[149]}, checksum {check}")
    seed = 2473
    check = 0
    total = 0
    for _ in range(2000):
        seed, case = random_case(seed)
        for got in min_cost(*case):
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} total cost, checksum {check}")


if __name__ == "__main__":
    main()
