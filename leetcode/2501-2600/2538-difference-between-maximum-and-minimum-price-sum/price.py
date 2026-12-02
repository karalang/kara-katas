# LeetCode #2538: Difference Between Maximum and Minimum Price Sum --
# Python mirror of the ★ arm (price.kara): one pass up a breadth-first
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


def main():
    fixed = [
        (6, [[0, 1], [1, 2], [1, 3], [3, 4], [3, 5]], [9, 8, 7, 6, 10, 5]),
        (3, [[0, 1], [1, 2]], [1, 1, 1]),
        (1, [], [7]),
        (2, [[1, 0]], [5, 3]),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [1, 10, 20, 30, 40]),
        (4, [[0, 1], [1, 2], [2, 3]], [100000, 1, 1, 100000]),
    ]
    for n, edges, price in fixed:
        print(f"n = {n}, price = {price} -> {max_output(n, edges, price)}")
    for count, most, top in [(2000, 8, 10), (20, 1000, 100000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = next_random() % most + 1
            edges = []
            for i in range(1, n):
                p = wide_random() % i
                if next_random() % 2 == 0:
                    edges.append([p, i])
                else:
                    edges.append([i, p])
            price = [wide_random() % top + 1 for _ in range(n)]
            answer = max_output(n, edges, price)
            total += answer
            check = (check * 31 + answer + 1) % 1000000007
        print(f"{count} random trees of up to {most} nodes: total {total}, checksum {check}")


main()
