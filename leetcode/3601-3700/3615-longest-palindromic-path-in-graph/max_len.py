#!/usr/bin/env python3
# LeetCode #3615: Longest
# Palindromic Path in Graph --
# the star arm mirrored in
# Python. Given n nodes 0..n-1,
# undirected edges, and a label
# character per node, return
# the maximum length of a
# simple path whose labels read
# as a palindrome.
#
# Grow palindromes from the
# centre out: a state is
# (mask, u, v), the visited set
# and the two ends (u <= v) of
# a palindromic simple path on
# exactly mask. Seeds are every
# single node and every
# equal-labelled edge; a step
# attaches an unvisited
# neighbour a of u and an
# unvisited neighbour b of v,
# a != b, with equal labels.
# The answer is the largest
# popcount(mask) over states
# reached through the queue,
# with a flattened seen table
# indexed (mask * n + u) * n + v.
# Output is byte-identical to
# max_len.kara.


def star_push(seen, queue, n, mask, u, v):
    x = min(u, v)
    y = max(u, v)
    idx = (mask * n + x) * n + y
    if not seen[idx]:
        seen[idx] = 1
        queue.append((mask, x, y))


def max_len(n, edges, label):
    if n < 1:
        return 0
    cs = list(label)
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = bytearray((1 << n) * n * n)
    queue = []
    for u in range(n):
        star_push(seen, queue, n, 1 << u, u, u)
    for u, v in edges:
        if cs[u] == cs[v]:
            star_push(seen, queue, n,
                      (1 << u) | (1 << v), u, v)
    ans = 1
    head = 0
    while head < len(queue):
        mask, u, v = queue[head]
        head += 1
        pc = bin(mask).count("1")
        if pc > ans:
            ans = pc
        for a in adj[u]:
            if mask & (1 << a) == 0:
                for b in adj[v]:
                    if (b != a
                            and mask & (1 << b) == 0
                            and cs[a] == cs[b]):
                        star_push(
                            seen, queue, n,
                            mask | (1 << a)
                            | (1 << b), a, b)
    return ans


# ---- test harness
# ------------------------
# The same cases as the Kara
# harness: the three examples,
# the extras (single node, empty
# graph, equal and unequal
# edges, complete graphs, star,
# cycle, diamond, two
# components), then the 200
# constructed big cases (n = 10,
# labels over {a, b, c}, edge
# probability 30/100) and the
# 1000 random cases (n in 1..8,
# edge probability 35/100) from
# the LCG (seed 3615), labels
# drawn first then one draw per
# pair i < j, every checksum
# folding an answer as
# check = (check * 131 + ans) %
# 1000000007.


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(rng, n, alpha_size, edge_pct):
    alpha = "abcdefghijklmnopqrstuvwxyz"
    label = []
    for _ in range(n):
        label.append(alpha[rng.next()
                           % alpha_size])
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.next() % 100 < edge_pct:
                edges.append([i, j])
    return n, edges, "".join(label)


def big_case(rng):
    return gen_case(rng, 10, 3, 30)


def random_case(rng):
    n = 1 + rng.next() % 8
    return gen_case(rng, n, 3, 35)


def main():
    cases = [
        (3, [[0, 1], [1, 2]], "aba"),
        (3, [[0, 1], [0, 2]], "abc"),
        (4, [[0, 2], [0, 3], [3, 1]],
         "bbac"),
        (1, [], "a"),
        (0, [], ""),
        (2, [[0, 1]], "aa"),
        (2, [[0, 1]], "ab"),
        (2, [], "aa"),
        (4, [[0, 1], [1, 2], [2, 3]],
         "abca"),
        (4, [[0, 1], [1, 2], [2, 3]],
         "abba"),
        (5, [[0, 1], [1, 2], [2, 3],
             [3, 4]], "abcba"),
        (4, [[0, 1], [0, 2], [0, 3],
             [1, 2], [1, 3], [2, 3]],
         "aabb"),
        (4, [[0, 1], [0, 2], [0, 3],
             [1, 2], [1, 3], [2, 3]],
         "aaab"),
        (5, [[0, 1], [0, 2], [0, 3],
             [0, 4], [1, 2], [1, 3],
             [1, 4], [2, 3], [2, 4],
             [3, 4]], "abcab"),
        (4, [[0, 1], [0, 2], [0, 3]],
         "baab"),
        (4, [[0, 1], [1, 2], [2, 3],
             [3, 0]], "abac"),
        (7, [[0, 1], [1, 2], [2, 3],
             [3, 4], [4, 5], [5, 6]],
         "aaabaaa"),
        (6, [[0, 1], [1, 2], [2, 3],
             [3, 4], [4, 5]], "abccbx"),
        (4, [[0, 1], [2, 3]], "abba"),
        (4, [[0, 1], [2, 3]], "aaaa"),
        (6, [[0, 1], [0, 2], [0, 3],
             [0, 4], [0, 5], [1, 2],
             [1, 3], [1, 4], [1, 5],
             [2, 3], [2, 4], [2, 5],
             [3, 4], [3, 5], [4, 5]],
         "aaaaab"),
        (6, [[0, 1], [1, 2], [2, 3],
             [3, 4], [4, 5]], "abcddc"),
        (8, [[0, 1], [1, 2], [2, 3],
             [3, 4], [4, 5], [5, 6],
             [6, 7]], "abcaabca"),
        (5, [[0, 1], [1, 2], [2, 3],
             [3, 4], [0, 4]], "aaaba"),
        (3, [[0, 1], [1, 2], [0, 2]],
         "aab"),
        (3, [[0, 1], [1, 2], [0, 2]],
         "abc"),
        (4, [[0, 1], [0, 2], [1, 3],
             [2, 3]], "abba"),
        (7, [[0, 1], [0, 2], [0, 3],
             [0, 4], [0, 5], [0, 6],
             [1, 2], [1, 3], [1, 4],
             [1, 5], [1, 6], [2, 3],
             [2, 4], [2, 5], [2, 6],
             [3, 4], [3, 5], [3, 6],
             [4, 5], [4, 6], [5, 6]],
         "aabbccd"),
        (7, [[0, 1], [1, 2], [2, 3],
             [3, 4], [4, 5], [5, 6]],
         "aaaaaaa"),
        (6, [[0, 1], [0, 2], [0, 3],
             [0, 4], [0, 5]], "ababaa"),
        (4, [[0, 1], [2, 3], [1, 2]],
         "baab"),
        (5, [[0, 1], [1, 2], [2, 3],
             [3, 4]], "ababa"),
    ]
    print(" ".join(str(max_len(n, e, s))
                   for n, e, s in cases))
    rng = Lcg(3615)
    big = 0
    for _ in range(200):
        big = fold(big, max_len(*big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3615)
    check = 0
    for _ in range(1000):
        check = fold(
            check, max_len(*random_case(rng)))
    print(f"1000 random cases: "
          f"checksum {check}")


if __name__ == "__main__":
    main()
