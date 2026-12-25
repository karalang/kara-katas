#!/usr/bin/env python3
# LeetCode #3547: Maximum Sum of Edge
# Values in a Graph -- Python mirror of
# the star arm: closed form. The graph
# is connected with degree at most 2,
# so it is a single path (m = n - 1
# edges) or a single cycle (m = n
# edges, n >= 3). With Q = 1^2 + ... +
# n^2 the maximum score is Q - (2n - 1)
# on a path and Q - (2n - 3) on a cycle
# (the pendulum arrangement 1, 3, 5,
# ..., 6, 4, 2 along the path, the
# cycle adding the closing edge
# 1 * 2 = 2). Only n and the edge count
# are read. Output is byte-identical to
# the Kara arms.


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


def label_of(i, size, mode):
    if mode == 1:
        return size - 1 - i
    if mode == 2:
        return (i + 1) % size
    return i


def shape_edges(edges, size, is_cycle, mode):
    for i in range(size - 1):
        edges.append([label_of(i, size, mode),
                      label_of(i + 1, size, mode)])
    if is_cycle and size >= 3:
        edges.append([label_of(size - 1, size, mode),
                      label_of(0, size, mode)])


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 8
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
    if n >= 3 and kind == 0:
        edges.append([perm[n - 1], perm[0]])
    return seed, (n, edges)


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def main():
    ns = [4, 6, 1, 2, 3, 3, 4, 5, 5, 6, 7, 7,
          8, 8, 5, 4]
    edge_cases = [
        [[0, 1], [1, 2], [2, 3]],
        [[0, 3], [4, 5], [2, 0], [1, 3],
         [2, 4], [1, 5]],
        [],
        [[0, 1]],
        [[0, 1], [1, 2]],
        [[0, 1], [1, 2], [2, 0]],
        [[0, 1], [1, 2], [2, 3], [3, 0]],
        [[0, 1], [1, 2], [2, 3], [3, 4]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 0]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5], [5, 6]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5], [5, 6], [6, 0]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5], [5, 6], [6, 7]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5], [5, 6], [6, 7], [7, 0]],
        [[2, 0], [0, 4], [4, 1], [1, 3]],
        [[3, 1], [1, 0], [0, 2]],
    ]
    shown = [max_score(ns[i], edge_cases[i])
             for i in range(len(ns))]
    print(" ".join(str(x) for x in shown))
    big = 0
    for s in range(1, 9):
        for mode in range(3):
            edges = []
            shape_edges(edges, s, False, mode)
            big = fold_check(big, max_score(s, edges))
            if s >= 3:
                cyc = []
                shape_edges(cyc, s, True, mode)
                big = fold_check(
                    big, max_score(s, cyc))
    print(f"big case: checksum {big}")
    seed = 3547
    check = 0
    for _case in range(1000):
        seed, (n, edges) = random_case(seed)
        check = fold_check(check,
                           max_score(n, edges))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
