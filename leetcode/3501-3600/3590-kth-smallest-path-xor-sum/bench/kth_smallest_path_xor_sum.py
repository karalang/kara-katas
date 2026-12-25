#!/usr/bin/env python3
# Bench for LeetCode #3590: the star arm on
# 10 cases of n = q = 20000, generated in
# the loop. For case c and node i >= 1,
# par[i] = ((i * 2654435761 + c * 40503) //
# 65536) % i -- a hash-shaped tree about 13
# deep on average, so the small-to-large
# merging moves sets through many levels --
# vals[i] = (i * 37 + c * 101) % 100001, and
# query i is [u, k] with u = (i * 104729 +
# c * 7919) % 20000 and k = 1 + (i * 31 + c)
# % 8. Generation is inside the timed region
# for every implementation. Python has no
# sorted set, so merging is over plain sets
# and the ascending order is materialized
# with sorted() only for nodes that carry
# queries. The sink folds every answer as
# check = (check * 131 + (got + 1) %
# 1000000007) % 1000000007 and prints "10
# cases: checksum N".


def kth_smallest_path_xor_sum(par, vals, queries):
    n = len(par)
    ans = [-1] * len(queries)
    if n == 0:
        return ans
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[par[i]].append(i)
    queries_at = [[] for _ in range(n)]
    for qi, (u, k) in enumerate(queries):
        queries_at[u].append((k, qi))
    pref = [0] * n
    pref[0] = vals[0]
    order = []
    stack = [0]
    while stack:
        u = stack.pop()
        order.append(u)
        for child in children[u]:
            pref[child] = pref[u] ^ vals[child]
            stack.append(child)
    sets = [None] * n
    for u in reversed(order):
        big = -1
        big_size = -1
        for child in children[u]:
            if len(sets[child]) > big_size:
                big_size = len(sets[child])
                big = child
        if big >= 0:
            s = sets[big]
            sets[big] = None
        else:
            s = set()
        s.add(pref[u])
        for child in children[u]:
            if child != big:
                s.update(sets[child])
                sets[child] = None
        sets[u] = s
        if queries_at[u]:
            ordered = sorted(s)
            for k, qi in queries_at[u]:
                if 1 <= k <= len(ordered):
                    ans[qi] = ordered[k - 1]
    return ans


def main():
    check = 0
    for c in range(10):
        par = [-1]
        vals = [(c * 101) % 100001]
        for i in range(1, 20000):
            par.append(((i * 2654435761
                         + c * 40503) // 65536) % i)
            vals.append((i * 37 + c * 101) % 100001)
        queries = []
        for i in range(20000):
            queries.append([(i * 104729
                             + c * 7919) % 20000,
                            1 + (i * 31 + c) % 8])
        ans = kth_smallest_path_xor_sum(par, vals,
                                        queries)
        for a in ans:
            check = (check * 131
                     + (a + 1) % 1000000007) \
                % 1000000007
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
