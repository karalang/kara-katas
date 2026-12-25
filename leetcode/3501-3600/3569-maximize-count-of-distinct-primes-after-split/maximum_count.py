#!/usr/bin/env python3
# LeetCode #3569: Maximize Count of
# Distinct Primes After Split -- Python
# mirror of the star arm: sieve up to
# the largest value in nums or any
# query, one occurrence set per value
# (the SortedSet of the Kara arm, read
# through min/max), and a lazy segment
# tree over split positions p = k - 1
# storing how many prime intervals
# [first, last) cover p, so each answer
# is the distinct prime count plus the
# segment tree root maximum. Point
# updates remove and re-add the old and
# new values' intervals around the
# occurrence-set update, exactly as in
# the Kara arm, and the caller's nums is
# copied first and never mutated. The
# output is byte-identical to the Kara
# arms.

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

# ---- test harness
# ------------------------
# The same cases, big case and 1000 LCG
# random cases (seed 3569) as the Kara
# arms' harness, generated identically;
# every checksum folds each answer as
# check = (check * 131 + got) %
# 1000000007.


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def main():
    cases = [
        ([2, 1, 3, 1, 2], [[1, 2], [3, 3]]),
        ([2, 1, 4], [[0, 1]]),
        ([2, 3], [[0, 5]]),
        ([1, 1], [[0, 2], [1, 2]]),
        ([2, 2, 2], [[1, 3], [1, 4]]),
        ([6, 10, 15], [[0, 2], [2, 2]]),
        ([7], [[0, 2]]),
        ([2, 3, 5, 7], [[3, 2]]),
        ([4, 6, 8, 9], [[0, 11], [3, 11]]),
        ([2, 1, 2, 1, 2], [[2, 3]]),
        ([3, 1, 3], [[0, 3], [2, 1]]),
        ([97, 89, 97], [[1, 83]]),
        ([2, 4, 3], [[1, 3]]),
    ]
    shown = []
    for nums, queries in cases:
        shown.extend(
            maximum_count(nums, queries))
    print(" ".join(str(x) for x in shown))
    vals = [1, 2, 3, 4, 6]
    big = 0
    for a in vals:
        for b in vals:
            for c in vals:
                for d in vals:
                    ans = maximum_count(
                        [a, b, c, d],
                        [[0, 2], [3, 5], [1, 1]])
                    for got in ans:
                        big = fold_check(big, got)
    print(f"big case: checksum {big}")
    seed = 3569

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) \
            % 2147483648
        return seed // 65536

    check = 0
    for _case in range(1000):
        n = 2 + next_random() % 9
        q = 1 + next_random() % 8
        nums = [1 + next_random() % 12
                for _i in range(n)]
        queries = []
        for _i in range(q):
            idx = next_random() % n
            val = 1 + next_random() % 12
            queries.append([idx, val])
        for got in maximum_count(nums,
                                 queries):
            check = fold_check(check, got)
    print("1000 random cases: checksum "
          f"{check}")


if __name__ == "__main__":
    main()
