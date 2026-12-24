#!/usr/bin/env python3
# LeetCode #3419 bench -- Python: the star arm
# (binary search the weight cap, DFS reachability
# on the reversed graph per cap) on 3 graphs from
# the LCG, each n = 20000 with 100000 edges (the
# constraint maximum): a chain i -> i - 1 so the
# answer always exists, plus 80001 random edges.
# Weights are 1 + next % 1000000, so at most 32768
# from this LCG. Threshold is 1. The checksum folds
# in each answer. Generation is inside the timed
# region.


def reachable(rev, n, cap):
    seen = [False] * n
    stack = [0]
    seen[0] = True
    count = 1
    while stack:
        u = stack.pop()
        for a, w in rev[u]:
            if w <= cap and not seen[a]:
                seen[a] = True
                count += 1
                stack.append(a)
    return count == n


def min_max_weight(n, edges, threshold):
    if n <= 1:
        return 0
    if threshold == 0:
        return -1
    rev = [[] for _ in range(n)]
    max_w = 0
    for a, b, w in edges:
        rev[b].append((a, w))
        max_w = max(max_w, w)
    if not reachable(rev, n, max_w):
        return -1
    lo, hi = 0, max_w
    while lo < hi:
        mid = (lo + hi) // 2
        if reachable(rev, n, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 20000
    seed = 3419
    check = 0
    for _q in range(3):
        edges = []
        for i in range(1, n):
            seed, r = next_random(seed)
            edges.append([i, i - 1, 1 + r % 1000000])
        for _i in range(80001):
            seed, r = next_random(seed)
            a = r % n
            seed, r = next_random(seed)
            b = r % n
            seed, r = next_random(seed)
            w = 1 + r % 1000000
            edges.append([a, b, w])
        got = min_max_weight(n, edges, 1)
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007
    print(f"3 queries: checksum {check}")


if __name__ == "__main__":
    main()
