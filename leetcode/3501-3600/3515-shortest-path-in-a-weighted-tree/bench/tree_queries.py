#!/usr/bin/env python3
# LeetCode #3515 bench -- Python: the star
# arm (Euler tour plus a Fenwick tree:
# subtree range-add of each update's delta,
# point query at tin[x] added to the
# initial root distance) on 30 random cases
# of n = 10000, q = 10000 from the LCG
# (seed 3515): a random recursive tree with
# weights in 1..=10000, then queries drawn
# half updates of a uniform edge, half
# distance queries. Generation is inside
# the timed region. The checksum folds in
# every answer.


def tree_queries(n, edges, queries):
    if n == 0:
        return []
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    parent = [0] * (n + 1)
    edge_w = [0] * (n + 1)
    dist = [0] * (n + 1)
    tin = [0] * (n + 1)
    tout = [0] * (n + 1)
    timer = 1
    # (node, parent, root distance, is-exit)
    stack = [(1, 0, 0, False)]
    while stack:
        u, p, d, exit_ = stack.pop()
        if exit_:
            tout[u] = timer - 1
        else:
            tin[u] = timer
            timer += 1
            dist[u] = d
            stack.append((u, p, d, True))
            for v, w in adj[u]:
                if v != p:
                    parent[v] = u
                    edge_w[v] = w
                    stack.append((v, u, d + w, False))
    bit = [0] * (n + 3)

    def fenwick_add(idx, delta):
        while idx <= n + 1:
            bit[idx] += delta
            idx += idx & -idx

    def fenwick_sum(idx):
        total = 0
        while idx > 0:
            total += bit[idx]
            idx -= idx & -idx
        return total

    ans = []
    for q in queries:
        if q[0] == 1:
            child = q[1] if parent[q[1]] == q[2] else q[2]
            delta = q[3] - edge_w[child]
            edge_w[child] = q[3]
            fenwick_add(tin[child], delta)
            fenwick_add(tout[child] + 1, -delta)
        else:
            ans.append(dist[q[1]] + fenwick_sum(tin[q[1]]))
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed, n, q, wmax):
    edges = []
    for node in range(2, n + 1):
        seed, r = next_random(seed)
        parent = 1 + r % (node - 1)
        seed, r = next_random(seed)
        edges.append([parent, node, 1 + r % wmax])
    queries = []
    for _i in range(q):
        seed, r = next_random(seed)
        if r % 2 == 0 and n > 1:
            seed, r = next_random(seed)
            e = edges[r % (n - 1)]
            seed, r = next_random(seed)
            flip = r % 2
            seed, r = next_random(seed)
            w = 1 + r % wmax
            if flip == 0:
                queries.append([1, e[0], e[1], w])
            else:
                queries.append([1, e[1], e[0], w])
        else:
            seed, r = next_random(seed)
            queries.append([2, 1 + r % n])
    return seed, edges, queries


def main():
    seed = 3515
    check = 0
    for _case in range(30):
        seed, edges, queries = random_case(
            seed, 10000, 10000, 10000)
        for x in tree_queries(10000, edges, queries):
            check = (check * 131 + x % 1000000007) % 1000000007
    print(f"30 random cases: checksum {check}")


if __name__ == "__main__":
    main()
