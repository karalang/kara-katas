# LeetCode #3004: Maximum Subtree of the Same Color -- mirrors
# subtree.kara: an explicit stack orders every node before its children,
# and the order walked back settles each node's size and whether its
# subtree is one color.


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


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def some_tree(n, seed):
    edges = []
    for i in range(1, n):
        p = next_random(seed) % i
        if next_random(seed) % 2 == 0:
            edges.append([p, i])
        else:
            edges.append([i, p])
    for i in range(len(edges) - 1, 0, -1):
        j = next_random(seed) % (i + 1)
        edges[i], edges[j] = edges[j], edges[i]
    return edges


def main():
    star3 = [[0, 1], [0, 2], [0, 3]]
    first = maximum_subtree_size(star3, [1, 1, 2, 3])
    second = maximum_subtree_size(star3, [1, 1, 1, 1])
    third = maximum_subtree_size([[0, 1], [0, 2], [2, 3], [2, 4]], [1, 2, 3, 3, 3])
    print(f"{first} {second} {third}")
    n = 50000
    path = [[i - 1, i] for i in range(1, n)]
    colors = [5] * n
    whole = maximum_subtree_size(path, colors)
    colors[n - 1] = 6
    tail = maximum_subtree_size(path, colors)
    star = [[0, i] for i in range(1, n)]
    colors[n - 1] = 5
    colors[0] = 9
    print(f"{whole} {tail} {maximum_subtree_size(star, colors)}")
    seed = [3004]
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 100
        edges = some_tree(n, seed)
        palette = [1, 2, 3, 10][next_random(seed) % 4]
        colors = [1 + next_random(seed) % palette for _ in range(n)]
        size = maximum_subtree_size(edges, colors)
        total += size
        check = (check * 31 + size) % 1000000007
    print(f"2000 random trees: sizes {total}, checksum {check}")


main()
