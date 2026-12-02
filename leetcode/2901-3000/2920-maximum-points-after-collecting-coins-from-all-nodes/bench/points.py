# LeetCode #2920: Maximum Points After Collecting Coins From All Nodes
# -- the bench's Python mirror (see points.kara).

LEVELS = 15


def maximum_points(edges, coins, k):
    n = len(coins)
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    parent = [-1] * n
    order = [0]
    i = 0
    while i < len(order):
        v = order[i]
        for u in adj[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
        i += 1
    best = [[0] * LEVELS for _ in range(n)]
    for v in reversed(order):
        for j in range(LEVELS):
            nxt = min(j + 1, LEVELS - 1)
            take = (coins[v] >> j) - k
            halve = coins[v] >> (j + 1)
            for u in adj[v]:
                if u != parent[v]:
                    take += best[u][j]
                    halve += best[u][nxt]
            best[v][j] = max(take, halve)
    return best[0][0]


def main():
    seed = 2920

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 6, 2, 100000
    reaches = [1, 3, 100000]
    cases = []
    for c in range(count):
        edges = []
        for i in range(1, n):
            parent = i - 1 - next_random() % min(i, reaches[c % 3])
            edges.append([parent, i])
        coins = [next_random() % 10001 for _ in range(n)]
        k = next_random() % 10001
        cases.append((edges, coins, k))
    check = 0
    for rnd in range(rounds):
        for edges, coins, k in cases:
            check = (check * 31 + maximum_points(edges, coins, k) + rnd) % 1000000007
    print(f"{count} trees of {n}, {rounds} rounds: checksum {check}")


main()
