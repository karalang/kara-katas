#!/usr/bin/env python3
# LeetCode #2479: Maximum XOR of Two Non-Overlapping
# Subtrees -- Python mirror of the star arm: subtree sums
# plus a binary trie that only holds finished, disjoint
# subtrees. Query each node's sum before descending,
# insert it after its descendants return, so the trie at
# query time holds exactly the subtrees finished in other
# branches. A chain has no disjoint pair and answers 0.


def adjacency(n, edges):
    adjacent = [[] for _ in range(n)]
    for a, b in edges:
        adjacent[a].append(b)
        adjacent[b].append(a)
    return adjacent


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
    adjacent = adjacency(n, edges)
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


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 9
    edges = []
    for i in range(1, n):
        seed, r = next_random(seed)
        edges.append([r % i, i])
    values = []
    for _ in range(n):
        seed, r = next_random(seed)
        values.append(1 + r % 16)
    return seed, n, edges, values


def main():
    shown = [
        max_xor(6, [[0,1],[0,2],[1,3],[1,4],[2,5]], [2,8,3,6,2,5]),
        max_xor(3, [[0,1],[1,2]], [4,6,1]),
        max_xor(2, [[0,1]], [5,9]),
        max_xor(1, [], [7]),
        max_xor(3, [[0,1],[0,2]], [1,8,7]),
        max_xor(3, [[0,1],[0,2]], [100,8,8]),
        max_xor(4, [[0,1],[1,2],[2,3]], [8,4,2,1]),
        max_xor(7, [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], [1,1,1,1,1,1,1]),
        max_xor(3, [[0,1],[0,2]], [1,1000000000,999999999]),
        max_xor(3, [[0,1],[0,2]], [1000000000,16,15]),
        max_xor(4, [[0,1],[0,2],[0,3]], [1,8,7,16]),
        max_xor(4, [[0,1],[1,2],[1,3]], [5,5,8,7]),
        max_xor(3, [[2,0],[1,0]], [1,8,7]),
        max_xor(5, [[0,1],[0,2],[2,3],[2,4]], [1,32,16,8,7]),
        max_xor(4, [[0,1],[0,2],[0,3]], [1,10,10,3]),
        max_xor(2, [[0,1]], [1,1]),
        max_xor(7, [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], [3,10,5,6,9,12,3]),
        max_xor(6, [[0,1],[0,2],[1,3],[2,4],[2,5]], [1,16,1,15,8,7]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: every rooted tree on 2..6 nodes with
    # every choice of values in {1, 8} -- 8564 combos
    check = 0
    total = 0
    for n in range(2, 7):
        parent_combos = 1
        for i in range(1, n):
            parent_combos *= i
        value_combos = 2 ** n
        for code in range(parent_combos * value_combos):
            rest = code
            values = []
            for _ in range(n):
                values.append(8 if rest % 2 == 1 else 1)
                rest //= 2
            edges = []
            for i in range(1, n):
                edges.append([rest % i, i])
                rest //= i
            got = max_xor(n, edges, values)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 8564 combos, {total} xor in all, checksum {check}")
    seed = 2479
    check = 0
    total = 0
    for _ in range(2000):
        seed, n, edges, values = random_case(seed)
        got = max_xor(n, edges, values)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} xor in all, checksum {check}")


if __name__ == "__main__":
    main()
