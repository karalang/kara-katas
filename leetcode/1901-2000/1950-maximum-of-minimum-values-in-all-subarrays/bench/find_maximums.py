#!/usr/bin/env python3
# LeetCode #1950 bench -- Python: the star arm (monotonic-stack
# spans plus suffix maximum) on 100 rounds of 50000-number arrays
# from the LCG, values below 1000000, each round's answer folded
# element by element into the checksum.


def find_maximums(nums):
    n = len(nums)
    prev = [-1] * n
    stack = []
    for i in range(n):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()
        if stack:
            prev[i] = stack[-1]
        stack.append(i)
    ans = [float("-inf")] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] > nums[i]:
            stack.pop()
        nxt = stack[-1] if stack else n
        span = nxt - prev[i] - 1
        if nums[i] > ans[span - 1]:
            ans[span - 1] = nums[i]
        stack.append(i)
    for i in range(n - 2, -1, -1):
        if ans[i + 1] > ans[i]:
            ans[i] = ans[i + 1]
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 1950
    check = 0
    for _ in range(100):
        nums = []
        for _ in range(50000):
            seed, r = next_random(seed)
            nums.append(r % 1000000)
        for x in find_maximums(nums):
            check = (check * 131 + x + 1) % 1000000007
    print(f"100 rounds of 50000-number arrays: checksum {check}")


if __name__ == "__main__":
    main()
