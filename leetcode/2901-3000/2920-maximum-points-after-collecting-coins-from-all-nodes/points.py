# LeetCode #2920: Maximum Points After Collecting Coins From All Nodes
# -- the Python mirror of the ★ arm (points.kara): the best per node and
# number of halvings, 0 to 14, filled in reverse breadth-first order.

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

    def random_tree(n, reach):
        edges = []
        for i in range(1, n):
            parent = i - 1 - next_random() % min(i, reach)
            if next_random() % 2 == 0:
                edges.append([parent, i])
            else:
                edges.append([i, parent])
        return edges

    print(f"{maximum_points([[0, 1], [1, 2], [2, 3]], [10, 10, 3, 3], 5)} {maximum_points([[0, 1], [0, 2]], [8, 4, 4], 0)}")
    print(maximum_points([[i - 1, i] for i in range(1, 2000)], [10000] * 2000, 10000))
    check = 0
    for c in range(2003):
        n = 2 + next_random() % 199 if c < 2000 else 100000
        reach = [1, 3, 100000][next_random() % 3]
        edges = random_tree(n, reach)
        top = [10, 1000, 10000][next_random() % 3]
        coins = [next_random() % (top + 1) for _ in range(n)]
        k = next_random() % (top + 1)
        check = (check * 31 + maximum_points(edges, coins, k)) % 1000000007
    print(f"2003 random trees: checksum {check}")


main()
