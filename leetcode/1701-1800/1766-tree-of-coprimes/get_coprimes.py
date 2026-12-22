#!/usr/bin/env python3
# LeetCode #1766: Tree of Coprimes -- Python mirror of the star
# arm: DFS keeping, for each value 1..50, a stack of the
# (depth, node) ancestors on the current root path carrying that
# value; a node's answer is the deepest stack top over the values
# coprime to its own (51x51 gcd table), pushed/popped around the
# subtree.

import sys

sys.setrecursionlimit(1000000)


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def coprime_table():
    return [[gcd(a, b) == 1 for b in range(51)] for a in range(51)]


def get_coprimes(nums, edges):
    n = len(nums)
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    table = coprime_table()
    stacks = [[] for _ in range(51)]
    ans = [-1] * n

    def dfs(node, parent, depth):
        v = nums[node]
        best_depth = -1
        best = -1
        for u in range(1, 51):
            if table[v][u] and stacks[u] and stacks[u][-1][0] > best_depth:
                best_depth, best = stacks[u][-1]
        ans[node] = best
        stacks[v].append((depth, node))
        for nb in adj[node]:
            if nb != parent:
                dfs(nb, node, depth + 1)
        stacks[v].pop()

    if n > 0:
        dfs(0, -1, 0)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(xs):
    return "[" + ",".join(str(x) for x in xs) + "]"


def fold(xs, check):
    check = (check * 131 + len(xs) + 2) % 1000000007
    for x in xs:
        check = (check * 131 + x + 2) % 1000000007
    return check


def heap_edges(n):
    return [[i, 2 * i + k] for i in range(n) for k in (1, 2) if 2 * i + k < n]


def main():
    shown = [
        show(get_coprimes([2, 3, 6, 2], [[0, 1], [1, 2], [1, 3]])),
        show(get_coprimes(
            [5, 6, 10, 2, 3, 6, 15],
            [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        )),
        show(get_coprimes([1], [])),
        show(get_coprimes([1, 1, 1, 1], [[0, 1], [1, 2], [1, 3]])),
    ]
    print(" | ".join(shown))
    seed = 1766
    n = 100000
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 50)
    print(f"100000 nodes: checksum {fold(get_coprimes(nums, heap_edges(n)), 0)}")
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        m = 1 + r % 30
        nums = []
        for _ in range(m):
            seed, r = next_random(seed)
            nums.append(1 + r % 50)
        edges = []
        for i in range(1, m):
            seed, r = next_random(seed)
            edges.append([r % i, i])
        check = fold(get_coprimes(nums, edges), check)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
