# LeetCode #3004: Maximum Subtree of the Same Color -- the bench twin of
# subtree.kara: an explicit stack orders every node before its
# children, and the order walked back settles each node's size and
# whether its subtree is one color.


def maximum_subtree_size(edges, colors):
    n = len(colors)
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    parent = [-1] * n
    order = []
    stack = [0]
    seen = [False] * n
    seen[0] = True
    while stack:
        v = stack.pop()
        order.append(v)
        for u in adj[v]:
            if not seen[u]:
                seen[u] = True
                parent[u] = v
                stack.append(u)
    size = [1] * n
    uniform = [True] * n
    best = 0
    for v in reversed(order):
        if uniform[v]:
            best = max(best, size[v])
        p = parent[v]
        if p >= 0:
            size[p] += size[v]
            if not uniform[v] or colors[v] != colors[p]:
                uniform[p] = False
    return best


seed = 3004


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 20, 50000, 10
    trees = []
    for _ in range(count):
        edges = []
        for i in range(1, n):
            p = next_random() % i
            edges.append([p, i])
        for i in range(len(edges) - 1, 0, -1):
            j = next_random() % (i + 1)
            edges[i], edges[j] = edges[j], edges[i]
        palette = 1 + next_random() % 3
        colors = [1 + next_random() % palette for _ in range(n)]
        trees.append((edges, colors))
    check = 0
    for rnd in range(rounds):
        for edges, colors in trees:
            check = (check * 31 + maximum_subtree_size(edges, colors) + rnd) % 1000000007
    print(f"{count} trees of {n} nodes, {rounds} rounds: checksum {check}")


main()
