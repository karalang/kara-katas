#!/usr/bin/env python3
# LeetCode #3655: XOR After Range
# Multiplication Queries II -- Python
# mirror of the star arm. Queries split
# at bound = isqrt(n) + 1: large strides
# are applied directly, small strides
# become (chain position, factor)
# events bucketed by (k, l % k) -- v at
# the first hit, its modular inverse
# just past the last -- and each touched
# residue chain is swept once carrying
# the running prefix product. An empty
# nums answers 0; empty queries answer
# the XOR of nums as given. The output
# is byte-identical to the Kara arms.

import math

MOD = 1000000007


def xor_after_queries(nums, queries):
    if not nums:
        return 0
    n = len(nums)
    a = list(nums)
    bound = math.isqrt(n) + 1
    events = [[[] for _ in range(k)]
              for k in range(bound + 1)]
    for l, r, k, v in queries:
        if k > bound:
            idx = l
            while idx <= r:
                a[idx] = a[idx] * v % MOD
                idx += k
        else:
            res = l % k
            t1 = (l - res) // k
            t2 = (r - res) // k
            events[k][res].append((t1, v))
            if t2 + 1 <= (n - 1 - res) // k:
                events[k][res].append(
                    (t2 + 1, pow(v, MOD - 2, MOD)))
    for k in range(1, bound + 1):
        for res in range(k):
            ev = events[k][res]
            if not ev:
                continue
            ev.sort()
            cur = 1
            ptr = 0
            t = 0
            idx = res
            while idx < n:
                while ptr < len(ev) and ev[ptr][0] == t:
                    cur = cur * ev[ptr][1] % MOD
                    ptr += 1
                if cur != 1:
                    a[idx] = a[idx] * cur % MOD
                idx += k
                t += 1
    ans = 0
    for x in a:
        ans ^= x
    return ans


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 60
    nums = [1 + (i * 37 + t * 11) % 1000
            for i in range(n)]
    queries = []
    for j in range(40):
        l = (j * 5 + t) % n
        r = l + (j * 7 + t * 3) % (n - l)
        k = 1 + (j * 3 + t) % 12
        v = 1 + (j * 13 + t * 7) % 1000
        queries.append([l, r, k, v])
    return nums, queries


def random_case(rng):
    n = 1 + rng.next() % 40
    nums = [1 + (rng.next() * 32768
                 + rng.next()) % 1000000000
            for _ in range(n)]
    q = 1 + rng.next() % 40
    queries = []
    for _ in range(q):
        l = rng.next() % n
        r = l + rng.next() % (n - l)
        k = 1 + rng.next() % n
        v = 1 + (rng.next() * 32768
                 + rng.next()) % 100000
        queries.append([l, r, k, v])
    return nums, queries


def main():
    cases = [
        ([1, 1, 1], [[0, 2, 1, 4]]),
        ([2, 3, 1, 5, 4],
         [[1, 4, 2, 3], [0, 2, 1, 2]]),
        ([798, 364, 542, 363],
         [[0, 3, 2, 18], [2, 2, 1, 16],
          [1, 3, 1, 18], [2, 2, 4, 3],
          [1, 2, 2, 10], [0, 2, 4, 6],
          [2, 3, 1, 3], [2, 3, 2, 19],
          [3, 3, 4, 15], [3, 3, 3, 16],
          [0, 2, 3, 2], [0, 1, 3, 18],
          [1, 2, 3, 12], [1, 3, 1, 3],
          [3, 3, 4, 5], [3, 3, 1, 8],
          [3, 3, 3, 12]]),
        ([5], []),
        ([7], [[0, 0, 1, 6]]),
        ([1, 2, 3, 4, 5], [[0, 4, 1, 1]]),
        ([2, 3, 4], [[0, 2, 5, 10]]),
        ([1, 1, 1, 1, 1], [[0, 4, 2, 3]]),
        ([1, 2, 3, 4, 5, 6], [[1, 5, 2, 10]]),
        ([2], [[0, 0, 1, 3], [0, 0, 1, 5]]),
        ([1000000000], [[0, 0, 1, 100000]]),
        ([500000004], [[0, 0, 1, 2]]),
        ([5, 5], [[0, 1, 1, 3]]),
        ([5, 5, 5], [[0, 2, 1, 3]]),
        ([1, 2, 3, 4],
         [[0, 1, 1, 10], [2, 3, 1, 100]]),
        ([1, 1, 1, 1],
         [[0, 3, 1, 2], [1, 2, 1, 3]]),
        ([3, 4, 5], [[0, 2, 3, 7]]),
        ([1, 2, 3], [[1, 1, 1, 100]]),
        ([1], [[0, 0, 1, 100000]]),
        ([999999999],
         [[0, 0, 1, 99999], [0, 0, 1, 99999]]),
        ([], []),
        ([10, 20, 30],
         [[2, 2, 1, 7], [0, 0, 1, 7]]),
        ([1, 2, 3, 4, 5, 6, 7, 8],
         [[0, 7, 3, 9], [1, 6, 2, 4]]),
        ([1000000000, 1000000000],
         [[0, 1, 1, 100000]]),
        ([6], [[0, 0, 1, 100000],
               [0, 0, 1, 100000],
               [0, 0, 1, 100000]]),
        ([1] * 16, [[0, 15, 5, 2], [1, 15, 6, 3]]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
         [[0, 9, 3, 10]]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
         [[0, 8, 3, 10]]),
        ([1] * 16,
         [[3, 15, 4, 100000], [0, 15, 1, 2]]),
        ([0, 5], [[0, 1, 1, 3]]),
    ]
    print(" ".join(
        str(xor_after_queries(nums, queries))
        for nums, queries in cases))
    big = 0
    for t in range(200):
        nums, queries = big_case(t)
        big = fold(big,
                   xor_after_queries(nums, queries))
    print(f"big case: checksum {big}")
    rng = Lcg(3655)
    check = 0
    for _ in range(1000):
        nums, queries = random_case(rng)
        check = fold(check,
                     xor_after_queries(nums, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
