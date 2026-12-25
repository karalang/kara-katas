#!/usr/bin/env python3
# Bench for LeetCode #3615: the
# star arm on 100 queries, each
# n = 14 with labels over
# {a, b, c, d} and each pair an
# edge with probability 35/100,
# generated in the loop from the
# LCG seeded 3615 -- state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state /
# 65536 -- continuing across
# queries. Labels are drawn
# first (draw % 4), then one
# draw per pair i < j in order
# (edge when draw % 100 < 35).
# Generation is inside the timed
# region for every
# implementation. The sink folds
# every answer as check =
# (check * 131 + ans) %
# 1000000007 and prints
# "100 cases: checksum N".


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


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    alpha = "abcdefghijklmnopqrstuvwxyz"
    rng = Lcg(3615)
    check = 0
    for _q in range(100):
        n = 14
        label = []
        for _i in range(n):
            label.append(alpha[rng.next() % 4])
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.next() % 100 < 35:
                    edges.append([i, j])
        check = (check * 131
                 + max_len(n, edges,
                           "".join(label))) \
            % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
