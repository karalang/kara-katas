#!/usr/bin/env python3
# LeetCode #3551 bench -- Python: the
# star arm (sort (digit sum, value)
# pairs, map each value to its
# destination index, answer n minus
# the cycle count) on 200 arrays of
# n = 10000 distinct values generated
# in the loop from the LCG (seed
# 3551). Element i starts as
# (i + 1) * 90000 plus a jitter draw
# below 90000 -- disjoint ranges, so
# the values are distinct and below
# 10^9 -- and a Fisher-Yates shuffle
# driven by the same LCG permutes
# them. Generation is inside the
# timed region. The checksum folds
# in every answer as check = (check *
# 131 + got + 1) % 1000000007.


def digit_sum(x):
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total


def min_swaps(nums):
    pairs = sorted((digit_sum(v), v)
                   for v in nums)
    dest = {v: i for i, (_ds, v)
            in enumerate(pairs)}
    visited = [False] * len(nums)
    cycles = 0
    for i in range(len(nums)):
        if not visited[i]:
            cycles += 1
            j = i
            while not visited[j]:
                visited[j] = True
                j = dest[nums[j]]
    return len(nums) - cycles


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    n = 10000
    seed = 3551
    check = 0
    for _case in range(200):
        nums = []
        for i in range(n):
            seed, draw = next_random(seed)
            nums.append((i + 1) * 90000
                        + draw % 90000)
        i = n - 1
        while i >= 1:
            seed, draw = next_random(seed)
            j = draw % (i + 1)
            nums[i], nums[j] = nums[j], nums[i]
            i -= 1
        got = min_swaps(nums)
        check = (check * 131 + got + 1) % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
