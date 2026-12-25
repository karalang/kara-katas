#!/usr/bin/env python3
# LeetCode #3585: Find Weighted Median Node
# in Tree -- Python mirror of the star arm:
# root at 0, binary lifting for depth, root
# distance and 2^k-th ancestors; per query,
# greedy lifting from u while still short of
# the halfway distance (answer is the next
# parent) or from v while still reaching it.
# A self-query returns u at once. The output
# is byte-identical to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + (got + 1) % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 12
    edges = []
    for i in range(1, n):
        p = rng.next() % i
        w = 1 + rng.next() % 9
        edges.append([p, i, w])
    q = 1 + rng.next() % 8
    queries = [[rng.next() % n, rng.next() % n]
               for _ in range(q)]
    return n, edges, queries


def main():
    cases = [
        (2, [[0, 1, 7]], [[1, 0], [0, 1]]),
        (3, [[0, 1, 2], [2, 0, 4]],
         [[0, 1], [2, 0], [1, 2]]),
        (5, [[0, 1, 2], [0, 2, 5], [1, 3, 1],
             [2, 4, 3]], [[3, 4], [1, 2]]),
        (1, [], [[0, 0]]),
        (4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]],
         [[0, 3], [3, 0], [0, 2], [1, 1]]),
        (3, [[0, 1, 5], [1, 2, 5]],
         [[0, 2], [2, 0]]),
        (4, [[0, 1, 10], [0, 2, 1], [0, 3, 1]],
         [[1, 2], [2, 3], [2, 1]]),
        (3, [[0, 1, 1000000000],
             [1, 2, 1000000000]],
         [[0, 2], [2, 0]]),
        (4, [[0, 1, 100], [1, 2, 1], [2, 3, 1]],
         [[0, 3], [3, 0]]),
        (3, [[0, 1, 3], [1, 2, 3]],
         [[0, 2], [2, 0]]),
        (5, [[0, 1, 2], [0, 2, 5], [1, 3, 1],
             [2, 4, 3]],
         [[0, 4], [4, 0], [3, 1], [1, 3],
          [3, 3]]),
        (3, [[0, 1, 2], [1, 2, 9]],
         [[0, 2], [2, 0]]),
        (6, [[0, 1, 4], [0, 2, 4], [1, 3, 4],
             [2, 4, 4], [4, 5, 4]],
         [[3, 5], [5, 3], [3, 4]]),
    ]
    shown = []
    for n, edges, queries in cases:
        shown.extend(weighted_median(n, edges, queries))
    print(" ".join(str(x) for x in shown))
    big_edges = [[i, i + 1, i % 7 + 1]
                 for i in range(89)]
    big_queries = [[i, j] for i in range(90)
                   for j in range(90)]
    big = 0
    for got in weighted_median(90, big_edges,
                               big_queries):
        big = fold_check(big, got)
    print(f"big case: checksum {big}")
    rng = Lcg(3585)
    check = 0
    for _ in range(1000):
        n, edges, queries = random_case(rng)
        for got in weighted_median(n, edges, queries):
            check = fold_check(check, got)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
