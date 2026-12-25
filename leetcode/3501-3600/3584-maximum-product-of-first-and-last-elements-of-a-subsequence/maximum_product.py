#!/usr/bin/env python3
# LeetCode #3584: Maximum Product of First
# and Last Elements of a Subsequence --
# Python mirror of the star arm. For m == 1
# the answer is the largest square. For
# m >= 2, scan the last index j from left to
# right keeping the minimum and maximum over
# the eligible first indices i <= j - m + 1;
# a nonnegative nums[j] pairs best with the
# prefix maximum, a negative one with the
# prefix minimum. The harness mirrors the
# Kara one exactly -- same cases, same big
# case, same LCG (seed 3584) -- so the output
# is byte-identical to the Kara arms. Answers
# can be negative, so checksums fold each
# answer as check = (check * 131 +
# ((got % 1000000007) + 1000000007) %
# 1000000007) % 1000000007.


def maximum_product(nums, m):
    if m == 1:
        return max(x * x for x in nums)
    pre_min = pre_max = nums[0]
    ans = None
    for j in range(m - 1, len(nums)):
        if j > m - 1:
            x = nums[j - m + 1]
            pre_min = min(pre_min, x)
            pre_max = max(pre_max, x)
        cand = (pre_max if nums[j] >= 0
                else pre_min) * nums[j]
        ans = cand if ans is None else max(ans, cand)
    return ans


def fold_check(check, got):
    return (check * 131
            + ((got % 1000000007) + 1000000007)
            % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 10
    return [rng.next() % 21 - 10 for _ in range(n)]


def main():
    cases = [
        ([-1, -9, 2, 3, -2, -3, 1], 1),
        ([1, 3, -5, 5, 6, -4], 3),
        ([2, -1, 2, -6, 5, 2, -5, 7], 2),
        ([5], 1),
        ([-5], 1),
        ([0, 0, 0], 2),
        ([-2, -3], 2),
        ([2, -3], 2),
        ([-2, 3], 2),
        ([3, 100, 4], 3),
        ([3, 100, 4], 2),
        ([-10, 1, 1, 1, -10], 3),
        ([-10, 1, 1, 1, 10], 3),
        ([100000, -100000], 2),
        ([-100000, 0, 100000], 1),
        ([-100000, 0, 100000], 3),
        ([1, -100, 2], 3),
        ([5, 4, 3, 2, 1], 5),
        ([5, 4, 3, 2, 1], 2),
        ([-5, -4, -3, -2, -1], 2),
        ([0, -7, 0], 2),
        ([-1, 10, -1, 10], 4),
    ]
    shown = [maximum_product(nums, m)
             for nums, m in cases]
    print(" ".join(str(x) for x in shown))
    vals = [-2, -1, 0, 1, 2]
    big = 0
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    for e in range(5):
                        nums = [vals[a], vals[b],
                                vals[c], vals[d],
                                vals[e]]
                        for m in range(1, 6):
                            big = fold_check(
                                big,
                                maximum_product(nums, m))
    print(f"big case: checksum {big}")
    rng = Lcg(3584)
    check = 0
    for _ in range(1000):
        nums = random_case(rng)
        m = 1 + rng.next() % len(nums)
        check = fold_check(
            check, maximum_product(nums, m))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
