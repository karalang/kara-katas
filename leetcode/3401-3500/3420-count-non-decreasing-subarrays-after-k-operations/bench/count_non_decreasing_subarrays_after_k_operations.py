#!/usr/bin/env python3
# LeetCode #3420 bench -- Python: the star arm
# (right-to-left sliding window over monotonic
# blocks) on 20 arrays from the LCG, each 100000
# long (the constraint maximum) with values in
# 0..999 and k = 5000. The checksum folds in each
# answer. Generation is inside the timed region.

from collections import deque


def count_non_decreasing_subarrays_after_k_operations(nums, k):
    if not nums:
        return 0
    n = len(nums)
    blocks = deque()
    cost = 0
    r = n - 1
    ans = 0
    for l in range(n - 1, -1, -1):
        x = nums[l]
        merged = 1
        while blocks and blocks[0][0] <= x:
            value, count = blocks.popleft()
            cost += (x - value) * count
            merged += count
        blocks.appendleft((x, merged))
        while cost > k and r >= l:
            value, count = blocks[-1]
            cost -= value - nums[r]
            if count == 1:
                blocks.pop()
            else:
                blocks[-1] = (value, count - 1)
            r -= 1
        if r >= l:
            ans += r - l + 1
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3420
    check = 0
    for _q in range(20):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(r % 1000)
        got = count_non_decreasing_subarrays_after_k_operations(nums, 5000)
        check = (check * 131 + got) % 1000000007
    print(f"20 queries: checksum {check}")


if __name__ == "__main__":
    main()
