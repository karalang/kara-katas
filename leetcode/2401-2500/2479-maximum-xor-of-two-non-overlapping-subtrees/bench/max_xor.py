#!/usr/bin/env python3
# LeetCode #2479 bench -- Python: the star arm (subtree
# sums plus a binary trie of finished, disjoint subtrees,
# queried before descending and inserted after) on 24
# random cases from the LCG: 500..1999 nodes each, node
# i > 0 hung on a uniform earlier parent, values
# 1 + (hi % 30000) * 32768 + lo from two LCG draws, so
# up to about 10^9 as in the constraints.


def trie_insert(next0, next1, x):
    node = 0
    for bit in range(47, -1, -1):
        if (x >> bit) & 1 == 0:
            if next0[node] < 0:
                next0[node] = len(next0)
                next0.append(-1)
                next1.append(-1)
            node = next0[node]
        else:
            if next1[node] < 0:
                next1[node] = len(next1)
                next0.append(-1)
                next1.append(-1)
            node = next1[node]


def trie_query(next0, next1, x):
    node = 0
    best = 0
    for bit in range(47, -1, -1):
        if (x >> bit) & 1 == 0:
            if next1[node] >= 0:
                best |= 1 << bit
                node = next1[node]
            else:
                node = next0[node]
        else:
            if next0[node] >= 0:
                best |= 1 << bit
                node = next0[node]
            else:
                node = next1[node]
    return best


def max_xor(n, edges, values):
    if n < 2:
        return 0
    adjacent = [[] for _ in range(n)]
    for a, b in edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    parent = [-1] * n
    order = []
    stack = [0]
    parent[0] = 0
    while stack:
        node = stack.pop()
        order.append(node)
        for child in adjacent[node]:
            if parent[child] < 0:
                parent[child] = node
                stack.append(child)
    sums = list(values)
    for node in reversed(order):
        if node != 0:
            sums[parent[node]] += sums[node]
    next0 = [-1]
    next1 = [-1]
    inserted = 0
    best = 0
    nodes = [0]
    parents = [-1]
    states = [0]
    while nodes:
        node = nodes.pop()
        par = parents.pop()
        state = states.pop()
        if state == 1:
            trie_insert(next0, next1, sums[node])
            inserted += 1
        else:
            if inserted > 0:
                got = trie_query(next0, next1, sums[node])
                if got > best:
                    best = got
            nodes.append(node)
            parents.append(par)
            states.append(1)
            for child in adjacent[node]:
                if child != par:
                    nodes.append(child)
                    parents.append(node)
                    states.append(0)
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2479
    check = 0
    for _ in range(24):
        seed, r = next_random(seed)
        n = 500 + r % 1500
        edges = []
        for i in range(1, n):
            seed, r = next_random(seed)
            edges.append([r % i, i])
        values = []
        for _ in range(n):
            seed, hi = next_random(seed)
            seed, lo = next_random(seed)
            values.append(1 + (hi % 30000) * 32768 + lo)
        got = max_xor(n, edges, values)
        check = (check * 131 + got) % 1000000007
    print(f"24 random cases: checksum {check}")


if __name__ == "__main__":
    main()
