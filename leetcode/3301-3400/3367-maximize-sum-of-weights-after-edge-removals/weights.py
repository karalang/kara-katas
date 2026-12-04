# LeetCode #3367 -- the ★ arm in Python: the tree rooted at 0 and walked
# in an order from a stack, so every node comes before its children; then
# in reverse, each node has two bests, one free to keep k edges to its
# children and one keeping k - 1 for the edge to its parent. A child
# offers the gain of keeping its edge, the weight plus its parent-edge
# best less its free best, and the node takes the largest gains above 0.


def maximize_sum_of_weights(edges, k):
    n = len(edges) + 1
    near = [[] for _ in range(n)]
    for u, v, w in edges:
        near[u].append((v, w))
        near[v].append((u, w))
    parent = [-1] * n
    up = [0] * n
    seen = [False] * n
    seen[0] = True
    order = []
    stack = [0]
    while stack:
        u = stack.pop()
        order.append(u)
        for v, w in near[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                up[v] = w
                stack.append(v)
    free = [0] * n
    held = [0] * n
    base = [0] * n
    gains = [[] for _ in range(n)]
    for u in reversed(order):
        g = sorted(gains[u], reverse=True)
        free[u] = base[u] + sum(x for x in g[:k] if x > 0)
        held[u] = base[u] + sum(x for x in g[:k - 1] if x > 0)
        p = parent[u]
        if p >= 0:
            base[p] += free[u]
            gains[p].append(up[u] + held[u] - free[u])
    return free[0]


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_weight(seed, top):
    return 1 + (next_random(seed) * 32768 + next_random(seed)) % top


def random_tree(seed, n, top):
    return [[next_random(seed) % i, i, random_weight(seed, top)] for i in range(1, n)]


def main():
    # LeetCode's two examples and three more: one edge with k of 1, a
    # star of three edges with k of 1, and a path with k of 1
    examples = [
        ([[0, 1, 4], [0, 2, 2], [2, 3, 12], [2, 4, 6]], 2),
        ([[0, 1, 5], [1, 2, 10], [0, 3, 15], [3, 4, 20], [3, 5, 5], [0, 6, 10]], 3),
        ([[0, 1, 7]], 1),
        ([[0, 1, 3], [0, 2, 9], [0, 3, 4]], 1),
        ([[0, 1, 5], [1, 2, 6], [2, 3, 5], [3, 4, 1]], 1),
    ]
    print(f"[{', '.join(str(maximize_sum_of_weights(*e)) for e in examples)}]")
    # 10^5 nodes, the constraints' most, weights up to 10^6: a random
    # tree with k of 2; a star with k of 1000; and a spine of 1000 nodes
    # with the rest hung on it at random, k of 3
    seed = [3367]
    n = 100000
    tree = random_tree(seed, n, 1000000)
    star = [[0, i, random_weight(seed, 1000000)] for i in range(1, n)]
    spine = [[i - 1 if i < 1000 else next_random(seed) % 1000, i, random_weight(seed, 1000000)] for i in range(1, n)]
    big = [
        maximize_sum_of_weights(tree, 2),
        maximize_sum_of_weights(star, 1000),
        maximize_sum_of_weights(spine, 3),
    ]
    print(f"[{', '.join(str(b) for b in big)}]")
    # 2000 random trees of 2 to 30 nodes, weights up to a top of 1 to 50,
    # k from 1 to 4
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 29
        top = 1 + next_random(seed) % 50
        edges = random_tree(seed, n, top)
        k = 1 + next_random(seed) % 4
        got = maximize_sum_of_weights(edges, k)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random trees: sum {total}, checksum {check}")


main()
