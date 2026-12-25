#!/usr/bin/env python3
# LeetCode #3544: Subtree Inversion Sum
# -- Python mirror of the star arm:
# memoized DFS over (node, since, parity),
# where since is the distance to the
# nearest inverted ancestor capped at k
# (since == k means inverting is legal)
# and parity is whether the inverted
# ancestors flip the node's own value.
# Not inverting passes min(k, since + 1)
# to the children; inverting flips the
# parity and resets since to min(k, 1).
# Output is byte-identical to the Kara
# arms.

import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def subtree_inversion_sum(edges, nums, k):
    n = len(nums)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    @lru_cache(maxsize=None)
    def best(node, parent, since, parity):
        own = -nums[node] if parity else nums[node]
        child_since = min(k, since + 1)
        total = own + sum(
            best(nb, node, child_since, parity)
            for nb in adj[node] if nb != parent)
        if since >= k:
            flipped = -own + sum(
                best(nb, node, min(k, 1), 1 - parity)
                for nb in adj[node] if nb != parent)
            total = max(total, flipped)
        return total

    return best(0, -1, k, 0)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 10
    edges = []
    for i in range(1, n):
        seed, draw = next_random(seed)
        edges.append([draw % i, i])
    nums = []
    for _ in range(n):
        seed, draw = next_random(seed)
        nums.append(draw % 21 - 10)
    seed, draw = next_random(seed)
    k = 1 + draw % 5
    return seed, (edges, nums, k)


def big_case():
    n = 16
    seed = 1234567
    edges = []
    for i in range(1, n):
        seed, draw = next_random(seed)
        edges.append([draw % i, i])
    nums = []
    for _ in range(n):
        seed, draw = next_random(seed)
        nums.append(draw % 41 - 20)
    return edges, nums


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    edge_cases = [
        [[0, 1], [0, 2], [1, 3], [1, 4],
         [2, 5], [2, 6]],
        [[0, 1], [1, 2], [2, 3], [3, 4]],
        [[0, 1], [0, 2]],
        [], [], [],
        [[0, 1]],
        [[0, 1], [1, 2]],
        [[0, 1], [1, 2]],
        [[0, 1], [1, 2]],
        [[0, 1], [0, 2], [0, 3]],
        [[0, 1], [1, 2]],
        [[0, 1], [1, 2]],
        [[0, 1], [0, 2]],
        [[0, 1], [0, 2]],
        [[0, 1], [0, 2], [1, 3], [1, 4],
         [2, 5], [2, 6]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5]],
        [[0, 1], [1, 2], [0, 3]],
    ]
    num_cases = [
        [4, -8, -6, 3, 7, -2, 5],
        [-1, 3, -2, 4, -5],
        [0, -1, -2],
        [-7], [7], [0],
        [5, -1],
        [-10, -10, 100],
        [-10, -10, 100],
        [-10, -10, 100],
        [1, -2, -3, 4],
        [3, 4, 5],
        [-3, -4, -5],
        [-10, 6, 6],
        [-10, 6, 6],
        [-4, 8, 6, -3, -7, 2, -5],
        [8, -3, -3, 8, -3, -3],
        [-6, -6, 10, -6],
    ]
    ks = [2, 2, 3, 1, 50, 3, 2, 2, 3, 50, 50,
          2, 2, 1, 2, 2, 3, 2]
    shown = [subtree_inversion_sum(
        edge_cases[i], num_cases[i], ks[i])
        for i in range(len(ks))]
    print(" ".join(str(x) for x in shown))
    big_edges, big_nums = big_case()
    big = 0
    for k in range(1, 17):
        big = fold_check(big, subtree_inversion_sum(
            big_edges, big_nums, k))
    print(f"big case: checksum {big}")
    seed = 3544
    check = 0
    for _ in range(1000):
        seed, (edges, nums, k) = random_case(seed)
        check = fold_check(check,
                           subtree_inversion_sum(
                               edges, nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
