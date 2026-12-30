#!/usr/bin/env python3
# LeetCode #3654: Minimum Sum After
# Divisible Sum Deletions -- Python
# mirror of the star arm. What survives
# a deletion sequence is a subsequence
# whose gaps each sum to a multiple of
# k. Scanning left to right, cur is the
# answer for the prefix so far and dp[r]
# the best prefix answer at prefix
# remainder r; the invariant cur % k
# equals the current prefix remainder,
# so adding x and letting cur fall to
# dp[cur % k] when that is smaller
# deletes the gap back to the best
# matching prefix. An empty array
# answers 0; k < 1 answers -1. The
# output is byte-identical to the Kara
# arms.

def min_array_sum(nums, k):
    if k < 1:
        return -1
    dp = [400000000000000] * k
    dp[0] = 0
    cur = 0
    for x in nums:
        cur += x
        r = cur % k
        if dp[r] < cur:
            cur = dp[r]
        dp[r] = cur
    return cur


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    k = 1 + (t * 7) % 11
    nums = [1 + (i * 5 + t * 3 + i * t) % 17
            for i in range(10)]
    return nums, k


def random_case(rng):
    n = 1 + rng.next() % 11
    k = 1 + rng.next() % 8
    nums = [1 + rng.next() % 12
            for _ in range(n)]
    return nums, k


def main():
    cases = [
        ([1, 1, 1], 2),
        ([3, 1, 4, 1, 5], 3),
        ([5], 5),
        ([5], 3),
        ([1], 1),
        ([2, 2], 4),
        ([2, 3], 4),
        ([1, 2, 3], 3),
        ([1, 2, 3], 6),
        ([4, 4, 4], 8),
        ([7, 1, 7], 7),
        ([1, 1, 1, 1], 2),
        ([1, 1, 1, 1, 1], 2),
        ([6, 1, 6], 6),
        ([3, 3, 3], 9),
        ([10, 20, 30], 7),
        ([1, 4, 1, 4], 5),
        ([2, 1, 2, 1, 2], 3),
        ([1000000], 100000),
        ([1000000, 1], 100000),
        ([5, 5, 5, 5], 10),
        ([1, 2, 4, 8], 15),
        ([8, 1, 1, 8], 9),
        ([4, 1, 1, 1, 4], 4),
        ([2, 3, 1, 2, 5], 4),
    ]
    print(" ".join(str(min_array_sum(nums, k))
                   for nums, k in cases))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold(big, min_array_sum(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3654)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold(check,
                     min_array_sum(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
