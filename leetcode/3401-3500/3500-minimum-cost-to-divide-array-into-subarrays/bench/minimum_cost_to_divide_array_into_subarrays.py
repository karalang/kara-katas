#!/usr/bin/env python3
# LeetCode #3500 bench -- Python: the star arm
# (regrouped DP as a monotone convex hull trick,
# O(n) per case) on 2000 random cases of length
# 1000 (the constraint maximum) with k, nums and
# cost values in 1..=1000 from the LCG (seed
# 3500; k drawn first, then nums, then cost).
# Generation is inside the timed region. The
# checksum folds in each answer.

from collections import deque


def minimum_cost(nums, cost, k):
    n = len(nums)
    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + nums[i]
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + cost[i]
    hull = deque()
    dp = 0
    for j in range(1, n + 1):
        i = j - 1
        line = (suffix[i], dp + (k - pref[i]) * suffix[i])
        while len(hull) >= 2 and (
            (hull[-1][1] - hull[-2][1]) * (hull[-1][0] - line[0])
            >= (line[1] - hull[-1][1]) * (hull[-2][0] - hull[-1][0])
        ):
            hull.pop()
        hull.append(line)
        x = pref[j]
        while len(hull) >= 2 and (
            hull[0][0] * x + hull[0][1]
            >= hull[1][0] * x + hull[1][1]
        ):
            hull.popleft()
        dp = hull[0][0] * x + hull[0][1]
    return dp


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3500
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        k = 1 + r % 1000
        nums = []
        for _i in range(1000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        cost = []
        for _i in range(1000):
            seed, r = next_random(seed)
            cost.append(1 + r % 1000)
        check = (check * 131 + minimum_cost(nums, cost, k)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
