#!/usr/bin/env python3
# LeetCode #3515: Shortest Path in a
# Weighted Tree -- Python mirror of the star
# arm: Euler tour plus a Fenwick tree. Root
# the tree at 1; an edge update changes the
# root distance of exactly the subtree below
# that edge, by the weight delta, and a
# subtree is a contiguous Euler-tour
# interval [tin, tout]. Record initial root
# distances and intervals with one iterative
# DFS, keep accumulated deltas in a Fenwick
# tree as range add / point query, and
# answer dist[x] plus the point value.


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


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def fold_vec(check, ans):
    for x in ans:
        check = fold_check(check, x)
    return check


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
    cases = [
        (2, [[1, 2, 7]],
         [[2, 2], [1, 1, 2, 4], [2, 2]]),
        (3, [[1, 2, 2], [1, 3, 4]],
         [[2, 1], [2, 3], [1, 1, 3, 7], [2, 2],
          [2, 3]]),
        (4, [[1, 2, 2], [2, 3, 1], [3, 4, 5]],
         [[2, 4], [2, 3], [1, 2, 3, 3], [2, 2],
          [2, 3]]),
        (1, [], [[2, 1]]),
        (2, [[2, 1, 5]],
         [[2, 2], [1, 2, 1, 9], [2, 2], [2, 1]]),
        (5, [[1, 2, 1], [2, 3, 2], [3, 4, 3],
             [4, 5, 4]],
         [[2, 5], [1, 3, 4, 10], [2, 5], [2, 3],
          [1, 1, 2, 100], [2, 2], [2, 5]]),
        (5, [[1, 2, 3], [1, 3, 1], [1, 4, 4],
             [1, 5, 1]],
         [[2, 2], [2, 3], [2, 4], [2, 5],
          [1, 1, 4, 40], [2, 4], [2, 2]]),
        (3, [[1, 2, 5], [2, 3, 6]],
         [[2, 3], [1, 2, 3, 6], [2, 3],
          [1, 3, 2, 1], [2, 3], [1, 1, 2, 5],
          [2, 2]]),
        (4, [[1, 2, 2], [1, 3, 3], [2, 4, 4]],
         [[2, 4], [1, 1, 3, 100], [2, 4], [2, 3]]),
        (3, [[1, 2, 2], [2, 3, 3]],
         [[1, 1, 2, 10], [1, 2, 3, 10], [2, 3],
          [2, 1]]),
        (2, [[1, 2, 10000]],
         [[2, 2], [1, 1, 2, 1], [2, 2]]),
        (7, [[1, 2, 1], [1, 3, 2], [2, 4, 3],
             [2, 5, 4], [3, 6, 5], [3, 7, 6]],
         [[2, 4], [2, 5], [2, 6], [2, 7],
          [1, 1, 2, 10], [2, 4], [2, 5], [2, 6]]),
    ]
    shown = []
    for n, edges, queries in cases:
        shown.extend(tree_queries(n, edges, queries))
    print(" ".join(str(x) for x in shown))
    # the big line: n = 120, q = 200, weights
    # in 1..=10000 from the LCG (seed 1234567).
    seed, big_edges, big_queries = random_case(
        1234567, 120, 200, 10000)
    print("big case: checksum "
          f"{fold_vec(0, tree_queries(120, big_edges, big_queries))}")
    # 1000 random cases from the LCG (seed
    # 3515): n in 1..=12, q in 1..=20, weights
    # in 1..=20.
    seed = 3515
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        q = 1 + r % 20
        seed, edges, queries = random_case(seed, n, q, 20)
        check = fold_vec(
            check, tree_queries(n, edges, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
