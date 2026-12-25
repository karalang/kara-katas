#!/usr/bin/env python3
# LeetCode #3559: Number of Ways to
# Assign Edge Weights II -- Python
# mirror of the star arm: binary-lifting
# LCA plus precomputed powers of two.
# A path of d >= 1 edges has exactly
# half of its 2^d weight assignments
# summing to an odd number, so the
# answer is 2^(d - 1) mod 1000000007,
# and 0 when u == v. Output is
# byte-identical to the Kara arms.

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


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 12
    edges = []
    for i in range(2, n + 1):
        seed, draw = next_random(seed)
        edges.append([1 + draw % (i - 1), i])
    seed, draw = next_random(seed)
    q = 1 + draw % 8
    queries = []
    for _ in range(q):
        seed, draw = next_random(seed)
        a = 1 + draw % n
        seed, draw = next_random(seed)
        b = 1 + draw % n
        queries.append([a, b])
    return seed, edges, queries


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    chain15 = [[i, i + 1] for i in range(1, 15)]
    cases = [
        ([[1, 2]], [[1, 1], [1, 2]]),
        ([[1, 2], [1, 3], [3, 4], [3, 5]],
         [[1, 4], [3, 4], [2, 5]]),
        ([], [[1, 1]]),
        ([[1, 2], [2, 3], [3, 4], [4, 5]],
         [[1, 5], [1, 3], [5, 2], [3, 3]]),
        ([[1, 2], [1, 3], [1, 4], [1, 5]],
         [[2, 3], [2, 5], [1, 4]]),
        (chain15, [[1, 15], [1, 8], [15, 1]]),
        ([[1, 2], [1, 3], [3, 4], [3, 5]],
         [[4, 1], [4, 3], [5, 2]]),
    ]
    shown = []
    for edges, queries in cases:
        shown.extend(assign_edge_weights(edges, queries))
    print(" ".join(str(x) for x in shown))
    big = 0
    bin_edges = [[i // 2, i] for i in range(2, 32)]
    bin_queries = [[a, b] for a in range(1, 32)
                   for b in range(a, 32)]
    for v in assign_edge_weights(bin_edges, bin_queries):
        big = fold_check(big, v)
    chain_queries = [[a, b] for a in range(1, 16)
                     for b in range(a, 16)]
    for v in assign_edge_weights(chain15, chain_queries):
        big = fold_check(big, v)
    star_edges = [[1, i] for i in range(2, 52)]
    star_queries = [[a, b] for a in range(2, 52)
                    for b in range(a + 1, 52)]
    for v in assign_edge_weights(star_edges, star_queries):
        big = fold_check(big, v)
    print(f"big case: checksum {big}")
    seed = 3559
    check = 0
    for _ in range(1000):
        seed, edges, queries = random_case(seed)
        for v in assign_edge_weights(edges, queries):
            check = fold_check(check, v)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
