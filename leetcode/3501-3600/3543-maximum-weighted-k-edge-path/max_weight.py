#!/usr/bin/env python3
# LeetCode #3543: Maximum Weighted K-Edge
# Path -- Python mirror of the star arm:
# boolean DP over (node, sum) iterated
# exactly k steps. cur[node] is the row of
# reachable sums at that node; each step
# extends every reachable (u, s) along
# every edge u -> v of weight w into
# (v, s + w) in a fresh table. Only sums
# below t can count and k edges sum to at
# most 10k, so rows keep width =
# min(t, 10k + 1) columns and a transition
# landing at or past width is dropped --
# exactly the strict "total < t" rule.
# k = 0 is the empty path, answer 0.
# Output is byte-identical to the Kara
# arms.


def max_weight(n, edges, k, t):
    if k == 0:
        return 0
    width = min(t, 10 * k + 1)
    cur = [[False] * width for _ in range(n)]
    for node in range(n):
        cur[node][0] = True
    for _step in range(k):
        nxt = [[False] * width for _ in range(n)]
        for u, v, w in edges:
            row_u = cur[u]
            row_v = nxt[v]
            for s in range(width - w):
                if row_u[s]:
                    row_v[s + w] = True
        cur = nxt
    for s in range(width - 1, -1, -1):
        if any(cur[node][s] for node in range(n)):
            return s
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 2 + draw % 9
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            seed, draw = next_random(seed)
            if draw % 2 == 0:
                seed, draw = next_random(seed)
                edges.append([i, j, 1 + draw % 10])
    seed, draw = next_random(seed)
    k = draw % 6
    seed, draw = next_random(seed)
    t = 1 + draw % 60
    return seed, (n, edges, k, t)


def big_case():
    n = 24
    seed = 1234567
    edges = []
    for i in range(n - 1):
        seed, draw = next_random(seed)
        edges.append([i, i + 1, 1 + draw % 10])
    for i in range(n):
        for j in range(i + 2, n):
            seed, draw = next_random(seed)
            if draw % 6 == 0:
                seed, draw = next_random(seed)
                edges.append([i, j, 1 + draw % 10])
    return n, edges


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    ns = [3, 3, 3, 1, 2, 2, 1, 2, 2, 3, 4, 4,
          5, 4, 4, 3, 3, 2]
    edge_cases = [
        [[0, 1, 1], [1, 2, 2]],
        [[0, 1, 2], [0, 2, 3]],
        [[0, 1, 6], [1, 2, 8]],
        [],
        [[0, 1, 5]],
        [],
        [],
        [[0, 1, 1]],
        [[0, 1, 1]],
        [[0, 1, 1], [1, 2, 1]],
        [[0, 1, 10], [1, 3, 10],
         [0, 2, 1], [2, 3, 1]],
        [[0, 1, 10], [1, 3, 10],
         [0, 2, 1], [2, 3, 1]],
        [[0, 1, 1], [3, 4, 9]],
        [[0, 1, 5], [1, 2, 5], [2, 3, 5],
         [0, 3, 10]],
        [[0, 1, 5], [1, 2, 5], [2, 3, 5],
         [0, 3, 10]],
        [[0, 1, 10], [1, 2, 10]],
        [[0, 1, 10], [1, 2, 10]],
        [[0, 1, 1]],
    ]
    ks = [2, 1, 1, 0, 0, 1, 1, 1, 1, 3, 2, 2,
          1, 3, 1, 2, 2, 1]
    ts = [4, 3, 6, 1, 3, 10, 10, 1, 2, 100, 15,
          21, 10, 16, 11, 20, 21, 600]
    shown = [max_weight(ns[i], edge_cases[i],
                        ks[i], ts[i])
             for i in range(len(ns))]
    print(" ".join(str(x) for x in shown))
    big_n, big_edges = big_case()
    big = 0
    for t in range(1, 82):
        big = fold_check(
            big, max_weight(big_n, big_edges, 8, t))
    print(f"big case: checksum {big}")
    seed = 3543
    check = 0
    for _case in range(1000):
        seed, (n, edges, k, t) = random_case(seed)
        check = fold_check(
            check, max_weight(n, edges, k, t))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
