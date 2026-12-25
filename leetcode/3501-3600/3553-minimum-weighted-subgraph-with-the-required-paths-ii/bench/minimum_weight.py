#!/usr/bin/env python3
# LeetCode #3553 bench -- Python: the
# star arm (binary-lifting LCA plus
# root distances, answer half the sum
# of the three pairwise distances) on
# 40 recursive trees of n = 10000
# nodes with 10000 queries each,
# generated in the loop from the LCG
# (seed 3553): node i attaches to a
# drawn earlier node with a drawn
# weight (1 + draw % 100000), then
# each query draws three terminals.
# Generation is inside the timed
# region. The checksum folds in every
# answer as check = (check * 131 +
# got + 1) % 1000000007.


def lca(up, depth, a, b):
    if depth[a] < depth[b]:
        a, b = b, a
    diff = depth[a] - depth[b]
    k = 0
    while diff > 0:
        if diff % 2 == 1:
            a = up[k][a]
        diff //= 2
        k += 1
    if a == b:
        return a
    k = len(up) - 1
    while k >= 0:
        if up[k][a] != up[k][b]:
            a = up[k][a]
            b = up[k][b]
        k -= 1
    return up[0][a]


def tree_dist(up, depth, dist, a, b):
    w = lca(up, depth, a, b)
    return dist[a] + dist[b] - 2 * dist[w]


def minimum_weight(edges, queries):
    n = len(edges) + 1
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    levels = 17
    up = [[0] * n for _ in range(levels)]
    depth = [0] * n
    dist = [0] * n
    seen = [False] * n
    seen[0] = True
    stack = [(0, 0)]
    while stack:
        u, p = stack.pop()
        up[0][u] = p
        for v, w in adj[u]:
            if not seen[v]:
                seen[v] = True
                depth[v] = depth[u] + 1
                dist[v] = dist[u] + w
                stack.append((v, u))
    for k in range(1, levels):
        for v in range(n):
            up[k][v] = up[k - 1][up[k - 1][v]]
    ans = []
    for a, b, c in queries:
        total = (tree_dist(up, depth, dist, a, b)
                 + tree_dist(up, depth, dist, b, c)
                 + tree_dist(up, depth, dist, a, c))
        ans.append(total // 2)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 10000
    seed = 3553
    check = 0
    for _case in range(40):
        edges = []
        for i in range(1, n):
            seed, draw = next_random(seed)
            p = draw % i
            seed, draw = next_random(seed)
            w = 1 + draw % 100000
            edges.append([p, i, w])
        queries = []
        for _q in range(10000):
            seed, draw = next_random(seed)
            a = draw % n
            seed, draw = next_random(seed)
            b = draw % n
            seed, draw = next_random(seed)
            c = draw % n
            queries.append([a, b, c])
        for v in minimum_weight(edges, queries):
            check = (check * 131 + v + 1) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
