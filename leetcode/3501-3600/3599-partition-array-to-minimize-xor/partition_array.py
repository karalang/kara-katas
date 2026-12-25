#!/usr/bin/env python3
# LeetCode #3599: Partition Array to
# Minimize XOR -- Python mirror of the star
# arm. Prefix XORs make every subarray XOR
# one operation: with pref[i] the XOR of
# nums[0:i], the subarray nums[j:i] XORs to
# pref[i] ^ pref[j]. The DP runs over part
# counts: prev[j] is the best (smallest
# possible largest XOR) way to partition
# the first j elements into part - 1
# subarrays, and cur[i] extends it with a
# last subarray nums[j:i], costing the
# larger of prev[j] and that subarray's
# XOR, minimized over every legal last cut
# j. Inputs outside the constraints (empty
# nums, k < 1, or k > n) answer -1. The
# output is byte-identical to the Kara
# arms.


def min_xor(nums, k):
    n = len(nums)
    if k < 1 or k > n:
        return -1
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] ^ nums[i]
    inf = 2000000000
    prev = [inf] * (n + 1)
    prev[0] = 0
    for part in range(1, k + 1):
        cur = [inf] * (n + 1)
        for i in range(part, n + 1):
            best = inf
            for j in range(part - 1, i):
                cand = max(prev[j],
                           pref[i] ^ pref[j])
                if cand < best:
                    best = cand
            cur[i] = best
        prev = cur
    return prev[n]


def fold(check, ans):
    return (check * 131 + ans + 2) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    cases = [
        [1, 2, 3], [2, 3, 3, 2],
        [1, 1, 2, 3, 1], [5], [5, 5], [5, 5],
        [8, 2, 4], [8, 2, 4], [8, 2, 4],
        [7, 7, 7, 7], [7, 7, 7, 7],
        [1000000000, 1000000000],
        [1000000000, 1], [3, 1, 4, 1, 5, 9],
        [10, 20, 30, 40], [8, 7, 8], [],
        [1, 2], [1, 2],
    ]
    ks = [
        2, 3, 2, 1, 2, 1, 3, 1, 2, 2, 3, 1,
        2, 3, 2, 2, 1, 0, 3,
    ]
    print(" ".join(str(min_xor(nums, k))
                   for nums, k in zip(cases, ks)))
    big = 0
    for n in range(1, 17):
        nums = [(i * 37 + n * 11) % 29 + 1
                for i in range(n)]
        for k in range(1, n + 1):
            big = fold(big, min_xor(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3599)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 12
        nums = [1 + rng.next() % 16
                for _ in range(n)]
        k = 1 + rng.next() % n
        check = fold(check, min_xor(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
