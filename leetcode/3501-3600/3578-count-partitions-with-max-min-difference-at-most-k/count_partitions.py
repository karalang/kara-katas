#!/usr/bin/env python3
# LeetCode #3578: Count Partitions With Max-
# Min Difference at Most K -- Python mirror of
# the star arm: dp over prefixes with a
# sliding window whose minimum and maximum are
# held in two monotonic deques of indices, and
# prefix sums of dp turning each dp[i] into
# one subtraction over the valid last-segment
# starts. Counts are modulo 10^9 + 7. The
# output is byte-identical to the Kara arms.


from collections import deque


def count_partitions(nums, k):
    n = len(nums)
    pref = [1]
    minq = deque()
    maxq = deque()
    left = 0
    dp = 0
    for i in range(n):
        while minq and nums[minq[-1]] >= nums[i]:
            minq.pop()
        minq.append(i)
        while maxq and nums[maxq[-1]] <= nums[i]:
            maxq.pop()
        maxq.append(i)
        while nums[maxq[0]] - nums[minq[0]] > k:
            if minq[0] == left:
                minq.popleft()
            if maxq[0] == left:
                maxq.popleft()
            left += 1
        dp = pref[i]
        if left > 0:
            dp -= pref[left - 1]
        dp %= 1000000007
        pref.append((pref[i] + dp) % 1000000007)
    return dp


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 2 + rng.next() % 8
    k = rng.next() % 7
    nums = [1 + rng.next() % 9 for _ in range(n)]
    return nums, k


def main():
    cases = [
        ([9, 4, 1, 3, 7], 4),
        ([3, 3, 4], 0),
        ([1], 0),
        ([5, 5], 0),
        ([5, 6], 0),
        ([5, 6], 1),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([3, 1, 2], 1),
        ([4, 4, 4, 4], 0),
        ([1, 9, 1, 9], 0),
        ([1, 9, 1, 9], 8),
        ([9, 4, 1, 3, 7], 100),
        ([2, 2, 1, 2], 0),
        ([2, 2, 1, 2], 1),
        ([1000000000, 1], 999999998),
        ([1000000000, 1], 999999999),
    ]
    shown = [count_partitions(nums, k) for nums, k in cases]
    print(" ".join(str(x) for x in shown))
    vals = [1, 2, 4, 7, 9]
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    for e in range(5):
                        nums = [vals[a], vals[b], vals[c],
                                vals[d], vals[e]]
                        k = (a + b + c + d + e) % 7
                        big = fold_check(
                            big, count_partitions(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3578)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold_check(check, count_partitions(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
