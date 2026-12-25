#!/usr/bin/env python3
# Bench for LeetCode #3589: the star arm (sieve to the
# largest value, prime positions and values,
# a sliding window over the prime subsequence
# held by two monotonic deques, and gap-prefix
# contributions per last prime) on 20 cases of
# n = 50000 (the constraint ceiling) with
# k = 2000, generated in the loop from the LCG
# (seed 3589, continuing across cases): each
# value combines two draws as (hi * 32768 +
# lo) % 50000 + 1, so about a tenth of the
# values are prime and the k = 2000 window over
# their values keeps advancing. Generation is
# inside the timed region for every
# implementation, and so is the sieve inside
# count_prime_gap_balanced, which runs once
# per case. The sink folds every answer as
# check = (check * 131 + got) % 1000000007
# and prints "20 cases: checksum N".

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


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3589)
    check = 0
    for _c in range(20):
        nums = []
        for _i in range(50000):
            hi = rng.next()
            lo = rng.next()
            nums.append((hi * 32768 + lo)
                        % 50000 + 1)
        got = count_prime_gap_balanced(nums, 2000)
        check = (check * 131 + got) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
