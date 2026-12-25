#!/usr/bin/env python3
# Bench for LeetCode #3607: the
# star arm on 3 cases generated in
# the loop. Each case has c =
# 20000 stations, 40000
# connections and 100000 queries
# drawn from the LCG seeded 3607
# -- state = (state * 1103515245
# + 12345) % 2147483648, draw =
# state / 65536 -- continuing
# across cases. Each connection
# is [1 + draw % c, 1 + draw % c]
# and each query is
# [1 + draw % 2, 1 + draw % c],
# so about half the queries take
# a station offline and the rest
# ask. Generation is inside the
# timed region for every
# implementation. The sink folds
# every answer as check =
# (check * 131 + ans + 1) %
# 1000000007, the +1 keeping -1
# nonnegative, and prints
# "3 cases: checksum N".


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


def main():
    c = 20000
    state = 3607
    check = 0
    for _case in range(3):
        connections = []
        for _i in range(40000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            a = 1 + (state // 65536) % c
            state = (state * 1103515245
                     + 12345) % 2147483648
            b = 1 + (state // 65536) % c
            connections.append([a, b])
        queries = []
        for _i in range(100000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            typ = 1 + (state // 65536) % 2
            state = (state * 1103515245
                     + 12345) % 2147483648
            x = 1 + (state // 65536) % c
            queries.append([typ, x])
        ans = process_queries(c, connections,
                              queries)
        for a in ans:
            check = (check * 131 + a + 1) \
                % 1000000007
    print(f"3 cases: checksum {check}")


if __name__ == "__main__":
    main()
