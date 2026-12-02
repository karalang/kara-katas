# LeetCode #2538: Difference Between Maximum and Minimum Price Sum --
# Python twin of bench/price.kara: the ★ arm, one pass up a breadth-first
# order, each node's dearest path down with and without the far end.


def max_output(n, edges, price):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    order = [0]
    parent = [-1] * n
    i = 0
    while i < len(order):
        v = order[i]
        for c in adj[v]:
            if c != parent[v]:
                parent[c] = v
                order.append(c)
        i += 1
    with_end = [0] * n
    without_end = [0] * n
    best = 0
    for v in reversed(order):
        with_v = price[v]
        without_v = 0
        for c in adj[v]:
            if c == parent[v]:
                continue
            best = max(best, with_v + without_end[c], without_v + with_end[c])
            with_v = max(with_v, with_end[c] + price[v])
            without_v = max(without_v, without_end[c] + price[v])
        with_end[v] = with_v
        without_end[v] = without_v
    return best


seed = 2538


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    a = next_random()
    return a * 32768 + next_random()


cases = []
for _ in range(20):
    edges = []
    for i in range(1, 100000):
        p = wide_random() % i
        if next_random() % 2 == 0:
            edges.append((p, i))
        else:
            edges.append((i, p))
    price = [wide_random() % 100000 + 1 for _ in range(100000)]
    cases.append((edges, price))
check = 0
for p in range(10):
    start = check % 20
    for i in range(20):
        edges, price = cases[(start + i) % 20]
        check = (check * 131 + max_output(100000, edges, price) + p) % 1000000007
print(f"10 passes over 20 trees of 100000 nodes: checksum {check}")
