# LeetCode #2925: Maximum Score After Applying Operations on a Tree --
# the Python mirror of the ★ arm (score.kara): every value taken, less
# the cheapest price to keep each root-to-leaf path healthy.


def maximum_score_after_operations(edges, values):
    n = len(values)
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
    keep = [0] * n
    for v in reversed(order):
        below = 0
        leaf = True
        for u in adj[v]:
            if u != parent[v]:
                below += keep[u]
                leaf = False
        keep[v] = values[v] if leaf else min(values[v], below)
    return sum(values) - keep[0]


def main():
    seed = 2925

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

    first = [[0, 1], [0, 2], [0, 3], [2, 4], [4, 5]]
    second = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]]
    print(f"{maximum_score_after_operations(first, [5, 2, 5, 2, 1, 1])} {maximum_score_after_operations(second, [20, 10, 9, 7, 4, 3, 5])}")
    print(maximum_score_after_operations([[i - 1, i] for i in range(1, 20000)], [1000000000] * 20000))
    check = 0
    for c in range(2003):
        n = 2 + next_random() % 199 if c < 2000 else 20000
        reach = [1, 3, 100000][next_random() % 3]
        edges = random_tree(n, reach)
        top = [10, 1000, 1000000000][next_random() % 3]
        values = []
        for _ in range(n):
            hi = next_random()
            values.append(1 + (hi * 32768 + next_random()) % top)
        check = (check * 31 + maximum_score_after_operations(edges, values)) % 1000000007
    print(f"2003 random trees: checksum {check}")


main()
