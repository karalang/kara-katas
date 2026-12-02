# LeetCode #2973: Find Number of Coins to Place in Tree Nodes -- the
# bench mirror of coins.kara: each subtree keeps its two smallest and three
# largest costs, the nodes handled in reverse breadth-first order.


def placed_coins(edges, cost):
    n = len(cost)
    nxt = [[] for _ in range(n)]
    for a, b in edges:
        nxt[a].append(b)
        nxt[b].append(a)
    order = [0]
    parent = [-1] * n
    at = 0
    while at < len(order):
        u = order[at]
        at += 1
        for v in nxt[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
    size = [1] * n
    kept = [[cost[u]] for u in range(n)]
    coins = [1] * n
    for u in reversed(order):
        mine = sorted(kept[u])
        if len(mine) > 5:
            mine = [mine[0], mine[1], mine[-3], mine[-2], mine[-1]]
        if size[u] >= 3:
            top = mine[-1] * mine[-2] * mine[-3]
            low = mine[0] * mine[1] * mine[-1]
            coins[u] = max(top, low, 0)
        p = parent[u]
        if p >= 0:
            size[p] += size[u]
            kept[p].extend(mine)
        kept[u] = mine
    return coins


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def tree(n):
    edges = []
    for v in range(1, n):
        u = next_random() % v
        if next_random() % 2 == 0:
            edges.append([u, v])
        else:
            edges.append([v, u])
    for i in range(len(edges) - 1, 0, -1):
        j = next_random() % (i + 1)
        edges[i], edges[j] = edges[j], edges[i]
    return edges


def fold(coins):
    check = 0
    for c in coins:
        check = (check * 31 + c % 1000000007 + 1000000007) % 1000000007
    return check


def main():
    count, n, rounds = 20, 20000, 10
    SEED[0] = 2973
    cases = []
    for _ in range(count):
        edges = tree(n)
        cost = [next_random() % 20001 - 10000 for _ in range(n)]
        cases.append((edges, cost))
    check = 0
    for rnd in range(rounds):
        for edges, cost in cases:
            check = (check * 31 + fold(placed_coins(edges, cost)) + rnd) % 1000000007
    print(f"{count} trees of {n} nodes, {rounds} rounds: checksum {check}")


main()
