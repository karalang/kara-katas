#!/usr/bin/env python3
# LeetCode #3524 bench -- Python: the
# star arm (remainder DP over subarrays
# ending at the current position) on
# 100 arrays of length 100000 (the
# constraint maximum) with k = 5 and
# values in 1..=20 from the LCG (seed
# 3524). Generation is inside the timed
# region. The checksum folds in each
# array's answer entries, in remainder
# order.


def find_x_value(nums, k):
    dp = [0] * k
    result = [0] * k
    for x in nums:
        v = x % k
        ndp = [0] * k
        ndp[v] += 1
        for r in range(k):
            ndp[(r * v) % k] += dp[r]
        for r in range(k):
            result[r] += ndp[r]
        dp = ndp
    return result


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3524
    check = 0
    for _case in range(100):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(1 + r % 20)
        ans = find_x_value(nums, 5)
        for x in ans:
            check = (check * 131 + x) % 1000000007
    print(f"100 arrays: checksum {check}")


if __name__ == "__main__":
    main()
