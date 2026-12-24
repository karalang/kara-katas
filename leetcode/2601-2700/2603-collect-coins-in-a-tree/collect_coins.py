#!/usr/bin/env python3
# LeetCode #2603: Collect Coins in a Tree -- the Python
# mirror of the star arm: peel coinless leaves in
# topological order, then two whole layers of leaves,
# and answer twice the edges that remain. Its output
# is byte-identical to collect_coins.kara.

from collections import deque


def collect_coins(coins, edges):
    n = len(coins)
    if n <= 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    degree = [len(adj[u]) for u in range(n)]
    removed = [False] * n
    queue = deque(u for u in range(n)
                  if degree[u] == 1 and coins[u] == 0)
    while queue:
        u = queue.popleft()
        if removed[u] or coins[u] == 1 or degree[u] != 1:
            continue
        removed[u] = True
        for v in adj[u]:
            if not removed[v]:
                degree[v] -= 1
                if degree[v] == 1 and coins[v] == 0:
                    queue.append(v)
    for _ in range(2):
        leaves = [u for u in range(n)
                  if not removed[u] and degree[u] == 1]
        for u in leaves:
            removed[u] = True
        for u in leaves:
            for v in adj[u]:
                if not removed[v]:
                    degree[v] -= 1
    kept = sum(1 for u, v in edges
               if not removed[u] and not removed[v])
    return 2 * kept


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    fixed = [
        ([1, 0, 0, 0, 0, 1],
         [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
        ([0, 0, 0, 1, 1, 0, 0, 1],
         [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (5, 6),
          (5, 7)]),
        ([1], []),
        ([0, 0], [(0, 1)]),
        ([1, 1], [(0, 1)]),
        ([1, 0, 0, 0, 1],
         [(0, 1), (1, 2), (2, 3), (3, 4)]),
        ([1, 0, 0, 0, 0, 0, 1],
         [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5),
          (5, 6)]),
        ([0, 1, 1, 1, 1],
         [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([0, 0, 0, 1, 0, 0, 1, 0, 0, 1],
         [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6),
          (0, 7), (7, 8), (8, 9)]),
        ([0, 0, 0, 0],
         [(0, 1), (1, 2), (2, 3)]),
        ([0, 0, 0, 0, 0, 0, 1],
         [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5),
          (5, 6)]),
        ([0, 0, 1, 1, 0, 0],
         [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
    ]
    parts = [str(collect_coins(coins, edges))
             for coins, edges in fixed]
    print("fixed: " + " ".join(parts))
    shapes = [
        [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
         (6, 7)],
        [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6),
         (0, 7)],
        [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6),
         (3, 7)],
        [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 6),
         (3, 7)],
    ]
    pow2 = [1, 2, 4, 8, 16, 32, 64, 128]
    check = 0
    total = 0
    for edges in shapes:
        for mask in range(256):
            coins = [(mask // pow2[i]) % 2 for i in range(8)]
            got = collect_coins(coins, edges)
            check = fold(check, got)
            total += got
    print(f"big sweep: 1024 cases, {total} in all, "
          f"checksum {check}")
    seed = [2603]
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 12
        edges = [(next_random(seed) % i, i)
                 for i in range(1, n)]
        coins = [next_random(seed) % 2 for _ in range(n)]
        got = collect_coins(coins, edges)
        check = fold(check, got)
        total += got
    print(f"2000 random trees: {total} in all, "
          f"checksum {check}")


if __name__ == "__main__":
    main()
