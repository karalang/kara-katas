#!/usr/bin/env python3
# LeetCode #3419: Minimize the Maximum Edge Weight
# of Graph -- Python mirror of the star arm: binary
# search the weight cap, testing each cap by DFS
# reachability from 0 on the reversed graph.
# Feasibility is monotone in the cap. The threshold
# never binds when it is at least 1 (one kept
# outgoing edge per node on a path to 0 is a spanning
# arborescence), so only threshold == 0 with n > 1
# is impossible on threshold grounds.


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


def fold_check(check, got):
    # answers can be -1, so fold back into range
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_max_weight(5, [[1, 0, 1], [2, 0, 2], [3, 0, 1], [4, 3, 1], [2, 1, 1]], 2),
        min_max_weight(5, [[0, 1, 1], [0, 2, 2], [0, 3, 1], [0, 4, 1], [1, 2, 1], [1, 4, 1]], 1),
        min_max_weight(5, [[1, 2, 1], [1, 3, 3], [1, 4, 5], [2, 3, 2], [3, 4, 2], [4, 0, 1]], 1),
        min_max_weight(5, [[1, 2, 1], [1, 3, 3], [1, 4, 5], [2, 3, 2], [4, 0, 1]], 1),
        min_max_weight(2, [[1, 0, 7]], 1),
        min_max_weight(2, [[0, 1, 7]], 1),
        min_max_weight(2, [[1, 0, 7], [1, 0, 3]], 1),
        min_max_weight(3, [[1, 1, 1], [2, 0, 5], [1, 0, 9]], 1),
        min_max_weight(3, [[1, 2, 4], [2, 0, 6], [1, 0, 10]], 1),
        min_max_weight(3, [[1, 2, 4], [2, 1, 4]], 1),
        min_max_weight(1, [], 0),
        min_max_weight(3, [[1, 0, 2], [2, 0, 3]], 0),
        min_max_weight(3, [[1, 0, 2], [2, 0, 3]], 5),
        min_max_weight(4, [[1, 2, 8], [2, 3, 2], [3, 0, 5]], 1),
        min_max_weight(4, [[1, 3, 2], [2, 3, 3], [3, 0, 4], [1, 0, 9], [2, 0, 9]], 1),
        min_max_weight(2, [[1, 0, 1000000]], 1),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: n = 60, each node i > 0 linked to
    # i - 1, straight to 0, and sideways to (i + 7) % 60.
    big = []
    for i in range(1, 60):
        big.append([i, i - 1, (37 * i) % 50 + 1])
        big.append([i, 0, (53 * i) % 97 + 1])
        big.append([i, (i + 7) % 60, (29 * i) % 31 + 1])
    print(f"big case: {min_max_weight(60, big, 1)}")
    # 2000 random cases: n in 2..8, up to 14 edges
    # with weights in 1..10, threshold in 0..2.
    seed = 3419
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 7
        seed, r = next_random(seed)
        m = r % 15
        edges = []
        for _i in range(m):
            seed, r = next_random(seed)
            a = r % n
            seed, r = next_random(seed)
            b = r % n
            seed, r = next_random(seed)
            w = 1 + r % 10
            edges.append([a, b, w])
        seed, r = next_random(seed)
        threshold = r % 3
        check = fold_check(check, min_max_weight(n, edges, threshold))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
