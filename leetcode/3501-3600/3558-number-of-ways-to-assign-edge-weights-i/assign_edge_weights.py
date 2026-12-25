#!/usr/bin/env python3
# LeetCode #3558: Number of Ways to
# Assign Edge Weights I -- Python mirror
# of the star arm: build the adjacency
# list, walk it breadth-first level by
# level from the root 1, and answer
# 2^(d-1) modulo 1000000007 for the
# deepest depth d (half of the 2^d
# weight assignments on the root-to-
# deepest path sum to an odd number), by
# binary exponentiation. Output is byte-
# identical to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def chain_edges(n):
    return [[i, i + 1] for i in range(1, n)]


def star_edges(n, center):
    return [[center, i] for i in range(1, n + 1)
            if i != center]


def binary_edges(n):
    return [[i // 2, i] for i in range(2, n + 1)]


def caterpillar_edges(spine):
    return (chain_edges(spine)
            + [[i, spine + i]
               for i in range(1, spine + 1)])


def two_chain_edges(a, b):
    edges = []
    previous = 1
    for i in range(2, a + 2):
        edges.append([previous, i])
        previous = i
    previous = 1
    for i in range(a + 2, a + b + 2):
        edges.append([previous, i])
        previous = i
    return edges


def random_case(seed):
    seed, draw = next_random(seed)
    n = 2 + draw % 59
    edges = []
    for i in range(2, n + 1):
        seed, draw = next_random(seed)
        edges.append([1 + draw % (i - 1), i])
    perm = list(range(n + 1))
    i = n
    while i > 2:
        seed, draw = next_random(seed)
        j = 2 + draw % (i - 1)
        perm[i], perm[j] = perm[j], perm[i]
        i -= 1
    relabelled = []
    for u, v in edges:
        seed, draw = next_random(seed)
        if draw % 2 == 1:
            relabelled.append([perm[v], perm[u]])
        else:
            relabelled.append([perm[u], perm[v]])
    k = len(relabelled) - 1
    while k > 0:
        seed, draw = next_random(seed)
        j = draw % (k + 1)
        relabelled[k], relabelled[j] = (
            relabelled[j], relabelled[k])
        k -= 1
    return seed, relabelled


def main():
    cases = [
        [[1, 2]],
        [[1, 2], [1, 3], [3, 4], [3, 5]],
        [[1, 2], [1, 3]],
        [[1, 2], [2, 3]],
        [[1, 2], [2, 3], [3, 4]],
        [[1, 2], [2, 3], [3, 4], [4, 5]],
        [[1, 2], [1, 3], [1, 4], [1, 5]],
        [[2, 1], [2, 3], [2, 4], [2, 5]],
    ]
    cases.append(binary_edges(7))
    cases.append(binary_edges(15))
    cases.append(chain_edges(17))
    cases.append(star_edges(17, 1))
    cases.append(star_edges(17, 2))
    cases.append(binary_edges(31))
    cases.append(binary_edges(63))
    shown = [assign_edge_weights(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for n in range(2, 18):
        big = fold_check(big,
                         assign_edge_weights(chain_edges(n)))
        big = fold_check(big,
                         assign_edge_weights(star_edges(n, 1)))
        if n > 2:
            big = fold_check(
                big, assign_edge_weights(star_edges(n, 2)))
        big = fold_check(big,
                         assign_edge_weights(binary_edges(n)))
        flipped = [[i + 1, i]
                   for i in range(n - 1, 0, -1)]
        big = fold_check(big,
                         assign_edge_weights(flipped))
    for spine in range(2, 10):
        big = fold_check(
            big, assign_edge_weights(caterpillar_edges(spine)))
    for a in range(1, 9):
        for b in range(1, 9):
            big = fold_check(
                big, assign_edge_weights(two_chain_edges(a, b)))
    print(f"big case: checksum {big}")
    seed = 3558
    check = 0
    for _case in range(1000):
        seed, edges = random_case(seed)
        check = fold_check(check,
                           assign_edge_weights(edges))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
