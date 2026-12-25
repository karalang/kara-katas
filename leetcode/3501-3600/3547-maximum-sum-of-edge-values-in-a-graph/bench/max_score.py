#!/usr/bin/env python3
# LeetCode #3547 bench -- Python: the star
# arm (closed form: Q - (2n - 1) on a
# path, Q - (2n - 3) on a cycle, with
# Q = 1^2 + ... + n^2) on 200 connected
# graphs generated in the loop from the
# LCG (seed 3547). Each graph has
# n = 10000 nodes in a single path, or
# a single cycle when its kind draw is
# 0 mod 3, with the node order along
# the path or cycle relabelled by a
# Fisher-Yates shuffle driven by the
# same LCG. Generation is inside the
# timed region; the arm itself reads
# only n and the edge count. The
# checksum folds in every answer as
# check = (check * 131 + got + 1) %
# 1000000007.


def max_score(n, edges):
    if n <= 1:
        return 0
    q = n * (n + 1) * (2 * n + 1) // 6
    if len(edges) == n:
        return q - (2 * n - 3)
    return q - (2 * n - 1)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 10000
    seed = 3547
    check = 0
    for _case in range(200):
        seed, draw = next_random(seed)
        kind = draw % 3
        perm = list(range(n))
        i = n - 1
        while i >= 1:
            seed, draw = next_random(seed)
            j = draw % (i + 1)
            perm[i], perm[j] = perm[j], perm[i]
            i -= 1
        edges = [[perm[k], perm[k + 1]]
                 for k in range(n - 1)]
        if kind == 0:
            edges.append([perm[n - 1], perm[0]])
        got = max_score(n, edges)
        check = (check * 131 + got + 1) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
