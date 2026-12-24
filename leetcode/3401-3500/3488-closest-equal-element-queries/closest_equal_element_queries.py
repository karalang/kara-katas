#!/usr/bin/env python3
# LeetCode #3488: Closest Equal Element Queries --
# Python mirror of the star arm: group the indices of
# each value once, binary-search the queried index
# inside its group, and take the nearer of the previous
# and next group members on the circle; a group of one
# answers -1.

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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = []
    shown += solve_queries([1, 3, 1, 4, 1, 3, 2], [0, 3, 5])
    shown += solve_queries([1, 2, 3, 4], [0, 1, 2, 3])
    shown += solve_queries([5], [0])
    shown += solve_queries([5, 5], [0, 1])
    shown += solve_queries([5, 6], [0, 1])
    shown += solve_queries([7, 7, 7], [0, 1, 2])
    shown += solve_queries([1, 2, 1], [0, 1, 2])
    shown += solve_queries([1, 2, 3, 1], [0, 3])
    shown += solve_queries([1, 2, 3, 4, 1], [0, 4, 2])
    shown += solve_queries([2, 1, 2, 1, 2], [0, 1, 2, 3, 4])
    shown += solve_queries([10, 20, 30, 20, 10, 40], [0, 1, 2, 3, 4, 5])
    shown += solve_queries([3, 1, 3], [0, 0, 2, 1])
    shown += solve_queries([1000000, 1, 1000000], [0, 2])
    shown += solve_queries([1, 1, 2, 2, 3, 3], [0, 1, 2, 3, 4, 5])
    shown += solve_queries([9, 1, 9, 2], [0, 2])
    shown += solve_queries([4, 5, 6, 7, 4, 8, 9, 10], [0, 4])
    print(" ".join(str(x) for x in shown))
    # the big line: n = 2000 values in 1..50 from the LCG
    # (seed 1234567), querying every index in order, sized
    # so the brute arm's per-query scan of the whole array
    # still finishes; the star and solution arms are
    # near-linear at the constraint maximum. The checksum
    # folds in each answer element.
    seed = 1234567
    nums = []
    for _i in range(2000):
        seed, r = next_random(seed)
        nums.append(1 + r % 50)
    queries = list(range(2000))
    check = 0
    for x in solve_queries(nums, queries):
        check = fold_check(check, x)
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed 3488), within
    # the constraints: n in 1..12 drawn first, then the n
    # values in 1..4, then the query count in 1..n, then
    # that many query indices in 0..n -- a small value
    # pool so duplicates, wrap-around neighbours and
    # singletons are all common. The checksum folds in
    # each answer element.
    seed = 3488
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 4)
        seed, r = next_random(seed)
        qn = 1 + r % n
        queries = []
        for _i in range(qn):
            seed, r = next_random(seed)
            queries.append(r % n)
        for x in solve_queries(nums, queries):
            check = fold_check(check, x)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
