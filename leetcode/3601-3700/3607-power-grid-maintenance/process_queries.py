#!/usr/bin/env python3
# LeetCode #3607: Power Grid
# Maintenance -- Python mirror
# of the star arm. Union-find
# over the connections gives the
# static grids; each root
# collects its members in
# increasing id order (sorted
# for free) and keeps a pointer
# into that list. A type-1 query
# answers x itself when online,
# otherwise lazily skips offline
# pointer entries and answers
# the smallest online gridmate,
# or -1 past the end; type-2
# takes x offline. A negative c
# is treated as 0, out-of-range
# stations are ignored (type-1
# answers -1), and an unknown
# query type is ignored. The
# output is byte-identical to
# the Kara arms.


def process_queries(c, connections,
                    queries):
    n = max(c, 0)
    parent = list(range(n + 1))
    size = [1] * (n + 1)

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    for e in connections:
        if len(e) < 2:
            continue
        a, b = e[0], e[1]
        if not (1 <= a <= n and 1 <= b <= n) \
                or a == b:
            continue
        ra, rb = find(a), find(b)
        if ra == rb:
            continue
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
    members = [[] for _ in range(n + 1)]
    for x in range(1, n + 1):
        members[find(x)].append(x)
    ptr = [0] * (n + 1)
    online = [True] * (n + 1)
    ans = []
    for q in queries:
        if len(q) < 2:
            continue
        typ, x = q[0], q[1]
        if not 1 <= x <= n:
            if typ == 1:
                ans.append(-1)
            continue
        if typ == 2:
            online[x] = False
        elif typ == 1:
            if online[x]:
                ans.append(x)
            else:
                root = find(x)
                row = members[root]
                while ptr[root] < len(row) \
                        and not online[
                            row[ptr[root]]]:
                    ptr[root] += 1
                if ptr[root] < len(row):
                    ans.append(row[ptr[root]])
                else:
                    ans.append(-1)
    return ans


def fold_answers(check, ans):
    for a in ans:
        check = (check * 131 + a + 1) \
            % 1000000007
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    c = 12
    connections = [[i, i + 1]
                   for i in range(1, c)
                   if (i * 3 + t) % 4 != 0]
    if t % 3 == 0:
        connections.append([1, c])
    if t % 5 == 0:
        connections.append([2, c - 1])
    queries = [[2 if (k + t) % 3 == 2 else 1,
                1 + (k * 5 + t * 3) % c]
               for k in range(40)]
    return c, connections, queries


def random_case(rng):
    c = 1 + rng.next() % 10
    m = rng.next() % (2 * c)
    connections = [[1 + rng.next() % c,
                    1 + rng.next() % c]
                   for _ in range(m)]
    qn = 1 + rng.next() % 30
    queries = [[1 + rng.next() % 2,
                1 + rng.next() % c]
               for _ in range(qn)]
    return c, connections, queries


def main():
    cases = [
        (5, [[1, 2], [2, 3], [3, 4], [4, 5]],
         [[1, 3], [2, 1], [1, 1], [2, 2], [1, 2]]),
        (3, [],
         [[1, 1], [2, 1], [1, 1]]),
        (1, [],
         [[1, 1], [2, 1], [1, 1], [2, 1], [1, 1]]),
        (1, [],
         [[2, 1], [1, 1]]),
        (2, [[1, 2]],
         [[2, 2], [1, 2], [1, 1]]),
        (2, [],
         [[2, 1], [1, 2], [1, 1]]),
        (5, [[1, 2], [3, 4]],
         [[2, 1], [1, 1], [2, 3], [1, 4], [2, 5], [1, 5], [2, 2], [1, 1]]),
        (4, [[4, 3], [3, 2], [2, 1]],
         [[2, 1], [2, 2], [1, 1], [2, 3], [1, 2], [2, 4], [1, 3]]),
        (5, [[3, 1], [3, 2], [3, 4], [3, 5]],
         [[2, 3], [1, 3], [2, 1], [1, 3], [2, 2], [2, 4], [1, 5], [2, 5], [1, 3]]),
        (3, [[1, 1], [1, 2], [2, 1], [2, 2]],
         [[2, 1], [1, 1], [1, 3]]),
        (6, [[1, 6], [2, 5], [6, 3]],
         [[2, 6], [1, 6], [2, 1], [1, 6], [2, 5], [1, 5], [1, 4]]),
        (3, [[1, 2], [2, 3]],
         [[2, 1], [2, 2], [2, 3], [1, 1], [1, 2], [1, 3]]),
        (3, [[1, 2]],
         []),
        (2, [[1, 2]],
         [[2, 1], [2, 2]]),
        (3, [[1, 2], [2, 3]],
         [[1, 3], [1, 2], [2, 3], [1, 3]]),
        (0, [],
         [[1, 1], [2, 1], [1, 1]]),
        (2, [[1, 2], [2, 9], [0, 1]],
         [[1, 9], [2, 9], [1, 0], [2, 1], [1, 1]]),
        (2, [[1, 2]],
         [[3, 1], [1, 2], [0, 1]]),
        (8, [[1, 2], [2, 3], [4, 5], [5, 6], [6, 7]],
         [[2, 1], [2, 2], [1, 1], [2, 4], [2, 5], [1, 6], [1, 8], [2, 3], [1, 2]]),
        (6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]],
         [[2, 1], [2, 2], [2, 3], [1, 1], [2, 4], [1, 1], [2, 5], [2, 6], [1, 1]]),
        (4, [[1, 2], [3, 4]],
         [[2, 2], [2, 4], [1, 2], [1, 4]]),
        (7, [[7, 1], [1, 4], [4, 6]],
         [[2, 7], [1, 7], [2, 1], [1, 7], [2, 4], [1, 7], [1, 2]]),
        (3, [[1, 2]],
         [[2, 1], [1, 1], [1, 1], [2, 2], [1, 1]]),
        (4, [[1, 3], [3, 2], [2, 4]],
         [[2, 1], [1, 1], [2, 2], [1, 1], [2, 3], [1, 4], [2, 4], [1, 1]]),
        (5, [[2, 3], [4, 5]],
         [[1, 5], [2, 5], [1, 5], [2, 4], [1, 5], [1, 1], [2, 2], [1, 2]]),
        (2, [[1, 2]],
         [[1, 1], [1, 2], [2, 1], [1, 1], [2, 2], [1, 2]]),
    ]
    print(" ".join(
        "[" + ",".join(
            str(a) for a in
            process_queries(c, conn, q)) + "]"
        for c, conn, q in cases))
    big = 0
    for t in range(200):
        c, conn, q = big_case(t)
        big = fold_answers(
            big, process_queries(c, conn, q))
    print(f"big case: checksum {big}")
    rng = Lcg(3607)
    check = 0
    for _ in range(1000):
        c, conn, q = random_case(rng)
        check = fold_answers(
            check, process_queries(c, conn, q))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
