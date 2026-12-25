#!/usr/bin/env python3
# Bench for LeetCode #3574: the star arm
# on 20 cases of n = 1500 with k = 750,
# generated in the loop from the LCG (seed
# 3574, continuing across cases): each
# value combines two draws as
# 1 + (hi * 32768 + lo) % 1000000000.
# Generation is inside the timed region
# for every implementation. The sink folds
# every answer as check = (check * 131 +
# got % 1000000007) % 1000000007 and prints
# "20 cases: checksum N".


def gcd2(a, b):
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def valuation(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def max_gcd_score(nums, k):
    n = len(nums)
    vals = [valuation(x) for x in nums]
    best = 0
    for i in range(n):
        g = 0
        minv = 64
        cnt = 0
        for j in range(i, n):
            g = gcd2(g, nums[j])
            if vals[j] < minv:
                minv = vals[j]
                cnt = 1
            elif vals[j] == minv:
                cnt += 1
            gg = g * 2 if cnt <= k else g
            score = (j - i + 1) * gg
            if score > best:
                best = score
    return best


def main():
    seed = 3574
    check = 0
    for _case in range(20):
        nums = []
        for _i in range(1500):
            seed = (seed * 1103515245 + 12345) % 2147483648
            hi = seed // 65536
            seed = (seed * 1103515245 + 12345) % 2147483648
            lo = seed // 65536
            nums.append(1 + (hi * 32768 + lo) % 1000000000)
        got = max_gcd_score(nums, 750)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"20 cases: checksum {check}")


if __name__ == "__main__":
    main()
