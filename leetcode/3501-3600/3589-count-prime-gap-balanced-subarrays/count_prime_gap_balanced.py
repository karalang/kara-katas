#!/usr/bin/env python3
# LeetCode #3589: Count Prime-Gap Balanced
# Subarrays -- the star arm mirrored in
# Python. Sieve up to the largest value, keep
# the prime positions and values, slide a
# window over the prime subsequence with two
# monotonic deques for its extremes, and for
# each last prime r add right_gap(r) times
# the sum of left gaps over the balanced
# first primes, read off a prefix sum. The
# harness below is the Kara harness exactly:
# the examples and extras, the big case over
# every length-5 array on 1..5 with
# k = code % 7, and 1000 LCG random cases
# (seed 3589). Output is byte-identical.

from collections import deque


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


def count_prime_gap_balanced(nums, k):
    if len(nums) < 2 or k < 0:
        return 0
    maxv = 2
    for x in nums:
        if x > maxv:
            maxv = x
    is_prime = sieve(maxv)
    pos = []
    val = []
    for i, x in enumerate(nums):
        if x >= 2 and is_prime[x]:
            pos.append(i)
            val.append(x)
    m = len(pos)
    if m < 2:
        return 0
    pref = [0]
    for i in range(m):
        prev = -1 if i == 0 else pos[i - 1]
        pref.append(pref[i] + pos[i] - prev)
    min_dq = deque()
    max_dq = deque()
    left = 0
    ans = 0
    for r in range(m):
        while min_dq and val[min_dq[-1]] >= val[r]:
            min_dq.pop()
        min_dq.append(r)
        while max_dq and val[max_dq[-1]] <= val[r]:
            max_dq.pop()
        max_dq.append(r)
        while val[max_dq[0]] - val[min_dq[0]] > k:
            if min_dq[0] == left:
                min_dq.popleft()
            if max_dq[0] == left:
                max_dq.popleft()
            left += 1
        if r >= 1 and left <= r - 1:
            right_gap = (pos[r + 1] if r + 1 < m
                         else len(nums)) - pos[r]
            ans += right_gap * (pref[r]
                                - pref[left])
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 12
    nums = [1 + rng.next() % 30
            for _ in range(n)]
    k = rng.next() % 16
    return nums, k


def main():
    cases = [
        ([1, 2, 3], 1),
        ([2, 3, 5, 7], 3),
        ([2, 2], 0),
        ([2, 3], 0),
        ([1, 1, 1], 10),
        ([2], 10),
        ([], 5),
        ([4, 6, 8, 9], 5),
        ([2, 4, 3], 1),
        ([1, 2, 4, 3, 1], 1),
        ([2, 11, 3], 1),
        ([2, 11, 3], 9),
        ([3, 5, 7, 11], 4),
        ([5, 5, 5], 0),
        ([2, 49999], 49997),
        ([2, 49999], 49996),
        ([1, 2, 3, 5, 7, 11], 2),
        ([7, 5, 3, 2], 5),
        ([2, 3, 4, 5], 3),
        ([10, 2, 10, 3, 10], 1),
        ([2, 7, 7, 2], 0),
        ([2, 7, 7, 2], 5),
        ([13, 17, 19, 23], 6),
    ]
    shown = [count_prime_gap_balanced(nums, k)
             for nums, k in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for code in range(3125):
        nums = []
        tmp = code
        for _ in range(5):
            nums.append(tmp % 5 + 1)
            tmp //= 5
        big = fold_check(
            big,
            count_prime_gap_balanced(nums,
                                     code % 7))
    print(f"big case: checksum {big}")
    rng = Lcg(3589)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_check(
            check,
            count_prime_gap_balanced(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
