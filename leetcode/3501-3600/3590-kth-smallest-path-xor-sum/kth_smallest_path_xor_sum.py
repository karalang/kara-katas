#!/usr/bin/env python3
# LeetCode #3590: Kth Smallest Path XOR
# Sum -- Python mirror of the star arm:
# bottom-up small-to-large merging of each
# subtree's distinct path-XOR set, taking
# the largest child's set over wholesale and
# unioning the smaller children's sets into
# it; queries grouped by node are answered
# from the sorted set at the moment it is
# complete. Python has no sorted set, so the
# set is a plain set and the ascending order
# is materialized with sorted() only for
# nodes that carry queries. The output is
# byte-identical to the Kara arms.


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


def fold_check(check, got):
    return (check * 131 + (got + 1) % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 12
    par = [-1]
    vals = [rng.next() % 16]
    for i in range(1, n):
        par.append(rng.next() % i)
        vals.append(rng.next() % 16)
    q = 1 + rng.next() % 12
    queries = []
    for _ in range(q):
        u = rng.next() % n
        k = 1 + rng.next() % n
        queries.append([u, k])
    return par, vals, queries


def main():
    pars = [
        [-1, 0, 0],
        [-1, 0, 1],
        [-1],
        [-1],
        [-1, 0, 1, 2],
        [-1, 0, 0, 0],
        [-1, 0, 0, 1],
        [-1, 0, 0, 1, 2],
        [-1, 0, 1],
        [-1, 0, 1],
        [-1, 0, 1, 1, 3],
        [-1, 0, 0],
    ]
    valss = [
        [1, 1, 1],
        [5, 2, 7],
        [0],
        [100000],
        [5, 5, 5, 5],
        [8, 1, 2, 3],
        [0, 0, 0, 0],
        [4, 1, 2, 1, 2],
        [100000, 100000, 1],
        [5, 2, 7],
        [2, 3, 4, 5, 6],
        [0, 7, 7],
    ]
    querieses = [
        [[0, 1], [0, 2], [0, 3]],
        [[0, 1], [1, 2], [1, 3], [2, 1]],
        [[0, 1]],
        [[0, 1]],
        [[0, 1], [0, 2], [0, 3], [1, 1],
         [1, 2], [3, 1]],
        [[0, 1], [0, 4], [1, 1], [2, 1]],
        [[0, 1], [0, 2]],
        [[0, 1], [0, 2], [0, 3], [1, 2],
         [2, 2]],
        [[0, 1], [0, 2], [0, 3], [1, 1]],
        [[2, 1], [0, 3], [0, 1], [2, 1]],
        [[0, 1], [0, 4], [1, 3], [3, 2]],
        [[0, 2], [1, 1], [0, 3]],
    ]
    shown = []
    for par, vals, queries in zip(pars, valss,
                                  querieses):
        shown.extend(
            kth_smallest_path_xor_sum(par, vals,
                                      queries))
    print(" ".join(str(x) for x in shown))
    big = 0
    for shape in range(3):
        par = [-1]
        vals = [11]
        for i in range(1, 64):
            if shape == 0:
                par.append(i - 1)
            elif shape == 1:
                par.append(0)
            else:
                par.append((i - 1) // 2)
            vals.append((i * 37 + 11) % 128)
        queries = []
        for u in range(64):
            queries.append([u, 1 + (u * 7) % 8])
            queries.append([u, 1 + (u * 13) % 32])
        for a in kth_smallest_path_xor_sum(par, vals,
                                           queries):
            big = fold_check(big, a)
    print(f"big case: checksum {big}")
    rng = Lcg(3590)
    check = 0
    for _ in range(1000):
        par, vals, queries = random_case(rng)
        for a in kth_smallest_path_xor_sum(par, vals,
                                           queries):
            check = fold_check(check, a)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
