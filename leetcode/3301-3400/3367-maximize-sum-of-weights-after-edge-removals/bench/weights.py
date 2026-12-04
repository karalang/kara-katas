# LeetCode #3367 -- the bench in Python, the ★ arm: the tree rooted at 0 and walked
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


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # a random tree of 10^5 nodes, the constraints' most, weights up to
    # 10^6, drawn once; then 10 rounds, the r-th setting one edge's
    # weight and answering with k = 1 + r % 5
    seed = [3367]
    n = 100000
    edges = [[next_random(seed) % i, i, 1 + (next_random(seed) * 32768 + next_random(seed)) % 1000000] for i in range(1, n)]
    total = 0
    check = 0
    for r in range(10):
        edges[r * 7919 % (n - 1)][2] = 1 + r * 104729 % 1000000
        got = maximize_sum_of_weights(edges, 1 + r % 5)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"10 rounds over 100000 nodes: sum {total}, checksum {check}")


main()
