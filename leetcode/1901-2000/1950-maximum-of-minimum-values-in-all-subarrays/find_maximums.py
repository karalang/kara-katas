#!/usr/bin/env python3
# LeetCode #1950: Maximum of Minimum Values in All Subarrays --
# Python mirror of the star arm: monotonic-stack spans (previous
# strictly smaller, next smaller-or-equal), best value per exact
# span, then a suffix maximum.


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


def fold(check, ans):
    for x in ans:
        check = (check * 131 + x + 1) % 1000000007
    return check


def main():
    shown = [
        [0, 1, 2, 4],
        [10, 20, 50, 10],
        [5],
        [3, 3, 3],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [2, 1, 2],
        [0, 0],
    ]
    print(" ".join(str(find_maximums(e)) for e in shown))
    seed = 1950
    big = []
    for _ in range(100000):
        seed, r = next_random(seed)
        big.append(r % 1000000000)
    print(f"big array: 100000 numbers, checksum {fold(0, find_maximums(big))}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _ in range(n):
            seed, r = next_random(seed)
            nums.append(r % 10)
        ans = find_maximums(nums)
        total += len(ans)
        check = fold(check, ans)
    print(f"2000 random cases: {total} answer numbers, checksum {check}")


if __name__ == "__main__":
    main()
