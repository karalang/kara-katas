#!/usr/bin/env python3
# LeetCode #3569 bench -- Python: the
# star arm (sieve, per-prime occurrence
# sets, lazy segment tree over split
# positions with range-add and root
# maximum; each answer is the distinct
# prime count plus the largest number of
# prime intervals [first, last) covering
# one split position) on 20 cases of n =
# 20000 and q = 20000 generated in the
# loop from the LCG (seed 3569,
# continuing across cases): each value
# combines two draws as (hi * 32768 +
# lo) % 100000 + 1, and each query is an
# index draw modulo 20000 followed by a
# value drawn the same way. Generation
# is inside the timed region for every
# implementation, and so is the sieve
# and occurrence-set build inside
# maximum_count, which runs once per
# case. The sink folds every answer as
# check = (check * 131 + got) %
# 1000000007.

def sieve(maxv):
    is_prime = [True] * (maxv + 1)
    is_prime[0] = False
    if maxv >= 1:
        is_prime[1] = False
    i = 2
    while i * i <= maxv:
        if is_prime[i]:
            j = i * i
            while j <= maxv:
                is_prime[j] = False
                j += i
        i += 1
    return is_prime


def maximum_count(nums, queries):
    n = len(nums)
    if n <= 1:
        return [0] * len(queries)
    a = list(nums)
    maxv = 2
    for x in a:
        if x > maxv:
            maxv = x
    for q in queries:
        if q[1] > maxv:
            maxv = q[1]
    is_prime = sieve(maxv)
    occ = [set() for _ in range(maxv + 1)]
    for i, x in enumerate(a):
        if x >= 2 and is_prime[x]:
            occ[x].add(i)
    splits = n - 1
    mx = [0] * (4 * splits + 4)
    lz = [0] * (4 * splits + 4)

    def seg_add(node, lo, hi, ql, qr, delta):
        if qr <= lo or hi <= ql:
            return
        if ql <= lo and hi <= qr:
            mx[node] += delta
            lz[node] += delta
            return
        mid = (lo + hi) // 2
        seg_add(node * 2, lo, mid, ql, qr,
                delta)
        seg_add(node * 2 + 1, mid, hi, ql,
                qr, delta)
        mx[node] = max(mx[node * 2],
                       mx[node * 2 + 1]) \
            + lz[node]

    def bump(value, delta):
        s = occ[value]
        if len(s) >= 2:
            first = min(s)
            last = max(s)
            if first < last:
                seg_add(1, 0, splits, first,
                        last, delta)

    distinct = 0
    for v in range(2, maxv + 1):
        if is_prime[v] and occ[v]:
            distinct += 1
            bump(v, 1)
    ans = []
    for idx, val in queries:
        old = a[idx]
        if old != val:
            if old >= 2 and is_prime[old]:
                bump(old, -1)
                occ[old].discard(idx)
                if not occ[old]:
                    distinct -= 1
                else:
                    bump(old, 1)
            a[idx] = val
            if val >= 2 and is_prime[val]:
                if not occ[val]:
                    distinct += 1
                else:
                    bump(val, -1)
                occ[val].add(idx)
                bump(val, 1)
        ans.append(distinct + mx[1])
    return ans


def main():
    seed = 3569

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) \
            % 2147483648
        return seed // 65536

    def next_value():
        hi = next_random()
        lo = next_random()
        return (hi * 32768 + lo) % 100000 + 1

    check = 0
    for _case in range(20):
        nums = [next_value()
                for _i in range(20000)]
        queries = []
        for _i in range(20000):
            idx = next_random() % 20000
            queries.append([idx, next_value()])
        for got in maximum_count(nums,
                                 queries):
            check = (check * 131 + got) \
                % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
