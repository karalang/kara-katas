#!/usr/bin/env python3
# LeetCode #3500: Minimum Cost to Divide Array
# Into Subarrays -- Python mirror of the star
# arm: regroup the k * i term so a subarray
# nums[i..j) costs (pref[j] - pref[i] + k) *
# suffix[i], then dp[j] is the minimum over
# lines y = suffix[i] * x + dp[i] +
# (k - pref[i]) * suffix[i] at x = pref[j],
# with slopes strictly decreasing and queries
# strictly increasing, so a monotone deque hull
# gives O(n).

from collections import deque


def minimum_cost(nums, cost, k):
    n = len(nums)
    if n == 0:
        return 0
    pref = [0]
    for x in nums:
        pref.append(pref[-1] + x)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + cost[i]
    hull = deque()

    def redundant(l1, l2, l3):
        return (l2[1] - l1[1]) * (l2[0] - l3[0]) >= (
            l3[1] - l2[1]
        ) * (l1[0] - l2[0])

    dp = 0
    for j in range(1, n + 1):
        i = j - 1
        line = (suffix[i], dp + (k - pref[i]) * suffix[i])
        while len(hull) >= 2 and redundant(hull[-2], hull[-1], line):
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed, n, vmax):
    seed, r = next_random(seed)
    k = 1 + r % vmax
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % vmax)
    cost = []
    for _i in range(n):
        seed, r = next_random(seed)
        cost.append(1 + r % vmax)
    return seed, nums, cost, k


def main():
    shown = [
        minimum_cost([3, 1, 4], [4, 6, 6], 1),
        minimum_cost(
            [4, 8, 5, 1, 14, 2, 2, 12, 1],
            [7, 2, 8, 4, 2, 2, 1, 1, 2],
            7,
        ),
        minimum_cost([5], [7], 3),
        minimum_cost([1, 1], [1, 1], 1),
        minimum_cost([2, 3], [4, 5], 2),
        minimum_cost([1, 1, 1], [1, 1, 1], 1),
        minimum_cost([], [], 1),
        minimum_cost([1], [1], 1),
        minimum_cost([1000], [1000], 1000),
        minimum_cost([1, 1000], [1000, 1], 1),
        minimum_cost([1000, 1], [1, 1000], 1),
        minimum_cost([1, 1], [1, 1], 1000),
        minimum_cost([3, 1, 4], [6, 6, 4], 1),
        minimum_cost([2, 2, 2], [3, 3, 3], 2),
        minimum_cost([10, 1, 10], [1, 10, 1], 5),
        minimum_cost([1, 2, 3, 4], [4, 3, 2, 1], 3),
        minimum_cost([4, 3, 2, 1], [1, 2, 3, 4], 3),
        minimum_cost([7], [1], 1000),
        minimum_cost([1, 1, 1, 1], [10, 1, 1, 10], 1),
        minimum_cost([5, 5], [5, 5], 5),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 20 with values in
    # 1..=1000 from the LCG (seed 1234567),
    # sized for the brute arm's enumeration.
    seed, big_nums, big_cost, big_k = random_case(
        1234567, 20, 1000
    )
    print(
        "big case: checksum "
        f"{fold_check(0, minimum_cost(big_nums, big_cost, big_k))}"
    )
    # 1000 random cases from the LCG (seed 3500):
    # length in 1..=12 drawn first, then k, nums
    # and cost with values in 1..=10.
    seed = 3500
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, nums, cost, k = random_case(seed, n, 10)
        check = fold_check(check, minimum_cost(nums, cost, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
