#!/usr/bin/env python3
# LeetCode #3488 bench -- Python: the star arm (group the
# indices of each value in a dict, binary-search the
# queried index inside its group, take the nearer group
# neighbour on the circle) on 50 random instances of
# n = 10000 values in 1..1000 with 10000 queries, from
# the LCG (seed 3488). Generation is inside the timed
# region. The checksum folds in each answer element.

from bisect import bisect_left


def solve_queries(nums, queries):
    n = len(nums)
    positions = {}
    for i, v in enumerate(nums):
        positions.setdefault(v, []).append(i)
    ans = []
    for q in queries:
        group = positions[nums[q]]
        if len(group) == 1:
            ans.append(-1)
        else:
            at = bisect_left(group, q)
            prev = group[(at + len(group) - 1) % len(group)]
            nxt = group[(at + 1) % len(group)]
            left = (q - prev + n) % n
            right = (nxt - q + n) % n
            ans.append(min(left, right))
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3488
    check = 0
    for _case in range(50):
        nums = []
        for _i in range(10000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        queries = []
        for _i in range(10000):
            seed, r = next_random(seed)
            queries.append(r % 10000)
        for x in solve_queries(nums, queries):
            check = (check * 131 + x) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
