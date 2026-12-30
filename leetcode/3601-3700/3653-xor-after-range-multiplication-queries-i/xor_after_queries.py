#!/usr/bin/env python3
# LeetCode #3653: XOR After Range
# Multiplication Queries I -- Python
# mirror of the star arm. Each query
# [l, r, k, v] multiplies nums[idx] by
# v modulo 1_000_000_007 for idx = l,
# l + k, ... while idx <= r; answer the
# XOR of the final array. Direct
# simulation on a copy, then an XOR
# fold. An empty nums answers 0. The
# output is byte-identical to the Kara
# arms.

MOD = 1000000007


def xor_after_queries(nums, queries):
    if not nums:
        return 0
    a = list(nums)
    for l, r, k, v in queries:
        for idx in range(l, r + 1, k):
            a[idx] = (a[idx] * v) % MOD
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
    n = 12
    nums = [1 + (i * 37 + t * 11) % 1000
            for i in range(n)]
    queries = []
    for j in range(15):
        l = (j * 5 + t) % n
        r = l + (j * 7 + t) % (n - l)
        k = 1 + (j * 3 + t) % 5
        v = 1 + (j * 13 + t * 7) % 100
        queries.append([l, r, k, v])
    return nums, queries


def random_case(rng):
    n = 1 + rng.next() % 12
    nums = [1 + rng.next() % 1000000000
            for _ in range(n)]
    q = 1 + rng.next() % 12
    queries = []
    for _ in range(q):
        l = rng.next() % n
        r = l + rng.next() % (n - l)
        k = 1 + rng.next() % n
        v = 1 + rng.next() % 100000
        queries.append([l, r, k, v])
    return nums, queries


def main():
    cases = [
        ([1, 1, 1], [[0, 2, 1, 4]]),
        ([2, 3, 1, 5, 4],
            [[1, 4, 2, 3], [0, 2, 1, 2]]),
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
            [0, 0, 1, 100000], [0, 0, 1, 100000]]),
    ]
    print(" ".join(str(xor_after_queries(n, q))
                   for n, q in cases))
    big = 0
    for t in range(200):
        n, q = big_case(t)
        big = fold(big, xor_after_queries(n, q))
    print(f"big case: checksum {big}")
    rng = Lcg(3653)
    check = 0
    for _ in range(1000):
        n, q = random_case(rng)
        check = fold(check, xor_after_queries(n, q))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
