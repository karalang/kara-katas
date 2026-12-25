#!/usr/bin/env python3
# LeetCode #3558 bench -- Python: the
# star arm (adjacency list, breadth-
# first levels from the root 1, answer
# 2^(d-1) modulo 1000000007 by binary
# exponentiation for the deepest depth
# d) on 20 trees of 20000 nodes
# generated in the loop from the LCG
# (seed 3558), each node i > 1
# attached to a uniform earlier node.
# Generation is inside the timed
# region. The checksum folds in every
# answer as check = (check * 131 + got
# + 1) % 1000000007.

def pow_mod(base, exp):
    result = 1
    b = base % 1000000007
    e = exp
    while e > 0:
        if e % 2 == 1:
            result = result * b % 1000000007
        b = b * b % 1000000007
        e //= 2
    return result


def assign_edge_weights(edges):
    if len(edges) == 0:
        return 0
    n = len(edges) + 1
    adj = [[] for _ in range(n + 1)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    depth = [-1] * (n + 1)
    depth[1] = 0
    frontier = [1]
    d = 0
    while frontier:
        nxt = []
        for u in frontier:
            for v in adj[u]:
                if depth[v] == -1:
                    depth[v] = d + 1
                    nxt.append(v)
        if nxt:
            d += 1
        frontier = nxt
    return pow_mod(2, d - 1)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3558
    check = 0
    for _case in range(20):
        edges = []
        for i in range(2, 20001):
            seed, draw = next_random(seed)
            edges.append([1 + draw % (i - 1), i])
        got = assign_edge_weights(edges)
        check = (check * 131 + got + 1) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
