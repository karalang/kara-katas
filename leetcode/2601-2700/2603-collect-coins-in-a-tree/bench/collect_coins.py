#!/usr/bin/env python3
# LeetCode #2603 bench -- Python: 20 random trees from the LCG, 1..32768
# vertices each (vertex i hangs off a uniform earlier
# vertex, then a coin with probability 1/8), the star
# leaf-pruning arm on each, n and the answer folded
# into the checksum.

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
    seed = [2603]
    check = 0
    for _ in range(20):
        n = 1 + next_random(seed) % 32768
        edges = [(next_random(seed) % i, i)
                 for i in range(1, n)]
        coins = [1 if next_random(seed) % 8 == 0 else 0
                 for _ in range(n)]
        check = fold(check, n)
        check = fold(check, collect_coins(coins, edges))
    print(f"20 random trees: checksum {check}")


if __name__ == "__main__":
    main()
