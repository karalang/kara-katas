#!/usr/bin/env python3
# Bench for LeetCode #3593: the star arm on
# 3 cases of n = 100000 (the constraint
# ceiling), random recursive trees generated
# in the loop. For case c an LCG seeded
# 3593 + c * 1000003 (seed = (seed *
# 1103515245 + 12345) % 2147483648, output
# seed / 65536) draws node 0's cost uniform
# in 1..10^9, then for each node i >= 1 a
# parent uniform below i and a cost uniform
# in 1..10^9. Generation is inside the
# timed region for every implementation.
# The sink folds every answer as check =
# (check * 131 + ans + 1) % 1000000007 and
# prints "3 cases: checksum N".


def min_increase(n, edges, cost):
    if n <= 1:
        return 0
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    parent = [-1] * n
    order = [0]
    idx = 0
    while idx < len(order):
        u = order[idx]
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
        idx += 1
    down = [0] * n
    ans = 0
    for u in reversed(order):
        best = 0
        for v in adj[u]:
            if parent[v] == u and down[v] > best:
                best = down[v]
        for v in adj[u]:
            if parent[v] == u and down[v] < best:
                ans += 1
        down[u] = cost[u] + best
    return ans


def main():
    check = 0
    for c in range(3):
        seed = 3593 + c * 1000003

        def next_random():
            nonlocal seed
            seed = (seed * 1103515245 + 12345) % 2147483648
            return seed // 65536

        edges = []
        cost = [1 + next_random() % 1000000000]
        for i in range(1, 100000):
            edges.append([next_random() % i, i])
            cost.append(1 + next_random() % 1000000000)
        ans = min_increase(100000, edges, cost)
        check = (check * 131 + ans + 1) % 1000000007
    print(f"3 cases: checksum {check}")


if __name__ == "__main__":
    main()
