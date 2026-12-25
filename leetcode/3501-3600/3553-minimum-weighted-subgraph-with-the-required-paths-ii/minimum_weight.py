#!/usr/bin/env python3
# LeetCode #3553: Minimum Weighted
# Subgraph With the Required Paths
# II -- Python mirror of the star
# arm: binary-lifting LCA plus root
# distances. The smallest subtree
# connecting three terminals a, b, c
# is the union of the three pairwise
# paths, and each of its edges lies
# on exactly two of those paths, so
# the answer is (d(a,b) + d(b,c) +
# d(a,c)) / 2. One stack walk from
# node 0 records depth and distance
# from the root; a binary lifting
# table up[k][v] (17 levels cover
# n <= 10^5) answers each LCA in
# O(log n). The node count is
# len(edges) + 1; a lone node
# answers 0 per query.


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


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 12
    edges = []
    for i in range(1, n):
        seed, draw = next_random(seed)
        p = draw % i
        seed, draw = next_random(seed)
        w = 1 + draw % 20
        edges.append([p, i, w])
    seed, draw = next_random(seed)
    q = 1 + draw % 8
    queries = []
    for _ in range(q):
        seed, draw = next_random(seed)
        a = draw % n
        seed, draw = next_random(seed)
        b = draw % n
        seed, draw = next_random(seed)
        c = draw % n
        queries.append([a, b, c])
    return seed, edges, queries


def main():
    cases = [
        ([[0, 1, 2], [1, 2, 3], [1, 3, 5],
          [1, 4, 4], [2, 5, 6]],
         [[2, 3, 4], [0, 2, 5]]),
        ([[1, 0, 8], [0, 2, 7]],
         [[0, 1, 2]]),
        ([], [[0, 0, 0]]),
        ([[0, 1, 7]],
         [[0, 1, 0], [1, 1, 1], [0, 0, 1]]),
        ([[0, 1, 1], [1, 2, 2], [2, 3, 3],
          [3, 4, 4]],
         [[0, 4, 2], [1, 3, 2], [0, 1, 4],
          [2, 2, 2]]),
        ([[0, 1, 5], [0, 2, 6], [0, 3, 7],
          [0, 4, 8]],
         [[1, 2, 3], [1, 1, 2], [0, 3, 4]]),
        ([[0, 1, 100000], [1, 2, 100000]],
         [[0, 2, 1]]),
        ([[0, 1, 2], [1, 2, 3], [1, 3, 5],
          [1, 4, 4], [2, 5, 6]],
         [[4, 3, 2]]),
    ]
    shown = []
    for edges, queries in cases:
        shown.extend(minimum_weight(edges, queries))
    print(" ".join(str(x) for x in shown))
    big_edges = [[i // 2, i, i + 1]
                 for i in range(1, 31)]
    big_queries = [[a, b, c]
                   for a in range(31)
                   for b in range(a + 1, 31)
                   for c in range(b + 1, 31)]
    big = 0
    for v in minimum_weight(big_edges, big_queries):
        big = fold_check(big, v)
    print(f"big case: checksum {big}")
    seed = 3553
    check = 0
    for _case in range(1000):
        seed, edges, queries = random_case(seed)
        for v in minimum_weight(edges, queries):
            check = fold_check(check, v)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
