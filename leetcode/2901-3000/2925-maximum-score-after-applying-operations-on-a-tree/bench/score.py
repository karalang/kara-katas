# LeetCode #2925: Maximum Score After Applying Operations on a Tree --
# the bench's Python mirror (see score.kara).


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

    count, rounds, n = 90, 3, 20000
    reaches = [1, 3, 100000]
    cases = []
    for c in range(count):
        edges = []
        for i in range(1, n):
            parent = i - 1 - next_random() % min(i, reaches[c % 3])
            edges.append([parent, i])
        values = []
        for _ in range(n):
            hi = next_random()
            values.append(1 + (hi * 32768 + next_random()) % 1000000000)
        cases.append((edges, values))
    check = 0
    for rnd in range(rounds):
        for edges, values in cases:
            check = (check * 31 + maximum_score_after_operations(edges, values) + rnd) % 1000000007
    print(f"{count} trees of {n}, {rounds} rounds: checksum {check}")


main()
