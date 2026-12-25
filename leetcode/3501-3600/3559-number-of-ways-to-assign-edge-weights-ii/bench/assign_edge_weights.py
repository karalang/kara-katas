#!/usr/bin/env python3
# LeetCode #3559 bench -- Python: the
# star arm (binary-lifting LCA plus
# precomputed powers of two) on 10
# recursive trees of n = 20000 nodes
# with 20000 queries each, generated
# in the loop from the LCG (seed
# 3559): node i attaches to a drawn
# earlier node, then each query draws
# two nodes. Generation is inside the
# timed region. The checksum folds in
# every answer as check = (check * 131
# + got + 1) % 1000000007.

MOD = 1000000007


def assign_edge_weights(edges, queries):
    n = len(edges) + 1
    adj = [[] for _ in range(n + 1)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    levels = 17
    up = [[1] * (n + 1) for _ in range(levels)]
    depth = [0] * (n + 1)
    seen = [False] * (n + 1)
    seen[1] = True
    stack = [1]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                depth[v] = depth[u] + 1
                up[0][v] = u
                stack.append(v)
    for k in range(1, levels):
        for v in range(1, n + 1):
            up[k][v] = up[k - 1][up[k - 1][v]]
    pow2 = [1] * (n + 1)
    for i in range(1, n + 1):
        pow2[i] = pow2[i - 1] * 2 % MOD

    def lca(a, b):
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
        for k in range(levels - 1, -1, -1):
            if up[k][a] != up[k][b]:
                a = up[k][a]
                b = up[k][b]
        return up[0][a]

    ans = []
    for u, v in queries:
        w = lca(u, v)
        dist = depth[u] + depth[v] - 2 * depth[w]
        ans.append(0 if dist == 0 else pow2[dist - 1])
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 20000
    seed = 3559
    check = 0
    for _case in range(10):
        edges = []
        for i in range(2, n + 1):
            seed, draw = next_random(seed)
            edges.append((1 + draw % (i - 1), i))
        queries = []
        for _q in range(20000):
            seed, draw = next_random(seed)
            a = 1 + draw % n
            seed, draw = next_random(seed)
            b = 1 + draw % n
            queries.append((a, b))
        for v in assign_edge_weights(edges, queries):
            check = (check * 131 + v + 1) % MOD
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
