#!/usr/bin/env python3
# Bench for LeetCode #3585: the star arm on 5 cases of
# n = 20000 nodes with 20000 queries each,
# generated in the loop from the LCG (seed
# 3585, continuing across cases): node i > 0
# attaches to a uniform earlier node with
# weight uniform in 1..1000000 (a random
# recursive tree, expected depth O(log n)),
# and query endpoints are uniform. Generation
# is inside the timed region for every
# implementation. The sink folds every answer
# as check = (check * 131 + (got + 1) %
# 1000000007) % 1000000007 and prints
# "5 cases: checksum N".


def weighted_median(n, edges, queries):
    ans = []
    if n == 0:
        return ans
    adj = [[] for _ in range(n)]
    for a, b, w in edges:
        adj[a].append((b, w))
        adj[b].append((a, w))
    depth = [-1] * n
    dist = [0] * n
    up = [[-1] * 17 for _ in range(n)]
    depth[0] = 0
    stack = [0]
    while stack:
        cur = stack.pop()
        for nb, w in adj[cur]:
            if depth[nb] == -1:
                depth[nb] = depth[cur] + 1
                dist[nb] = dist[cur] + w
                up[nb][0] = cur
                stack.append(nb)
    for k in range(1, 17):
        for v in range(n):
            mid = up[v][k - 1]
            if mid != -1:
                up[v][k] = up[mid][k - 1]

    def lca(a, b):
        if depth[a] < depth[b]:
            a, b = b, a
        diff = depth[a] - depth[b]
        k = 0
        while diff > 0:
            if diff % 2 == 1:
                a = up[a][k]
            diff //= 2
            k += 1
        if a == b:
            return a
        for j in range(16, -1, -1):
            if up[a][j] != -1 and up[a][j] != up[b][j]:
                a = up[a][j]
                b = up[b][j]
        return up[a][0]

    for u, v in queries:
        if u == v:
            ans.append(u)
            continue
        w = lca(u, v)
        total = dist[u] + dist[v] - 2 * dist[w]
        need = (total + 1) // 2
        up_len = dist[u] - dist[w]
        if need <= up_len:
            cur = u
            for j in range(16, -1, -1):
                anc = up[cur][j]
                if anc != -1 and dist[u] - dist[anc] < need:
                    cur = anc
            ans.append(up[cur][0])
        else:
            target = dist[w] + (need - up_len)
            cur = v
            for j in range(16, -1, -1):
                anc = up[cur][j]
                if (anc != -1 and depth[anc] >= depth[w]
                        and dist[anc] >= target):
                    cur = anc
            ans.append(cur)
    return ans


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3585)
    check = 0
    for _ in range(5):
        edges = []
        for i in range(1, 20000):
            p = rng.next() % i
            w = 1 + rng.next() % 1000000
            edges.append([p, i, w])
        queries = [[rng.next() % 20000,
                    rng.next() % 20000]
                   for _ in range(20000)]
        for got in weighted_median(20000, edges,
                                   queries):
            check = (check * 131
                     + (got + 1) % 1000000007) % 1000000007
    print(f"5 cases: checksum {check}")


if __name__ == "__main__":
    main()
