#!/usr/bin/env python3
# Bench for LeetCode #3670: the star arm on
# 200 cases generated in the loop. The LCG
# seeded 3670 -- state = (state * 1103515245
# + 12345) % 2147483648 -- continues across
# cases, and each case is 10000 elements,
# each element state % 4095 + 1 after one
# LCG step, so values span 1..4095 and the
# SOS table is 4096 wide: about 25000 DP
# steps against 10000 seeded and queried
# elements per case. Each answer folds into
# the sink as check = (check * 131 + ans) %
# 1000000007. Generation is inside the timed
# region for every implementation. Prints
# "200 cases: checksum N".
#


def max_product_no_common_bits(nums):
    max_val = max(nums, default=0)
    width = max_val.bit_length()
    size = 1 << width
    dp = [0] * size
    for x in nums:
        dp[x] = x
    for bit in range(width):
        step = 1 << bit
        for base in range(0, size, 2 * step):
            for mask in range(base + step,
                              base + 2 * step):
                if dp[mask - step] > dp[mask]:
                    dp[mask] = dp[mask - step]
    full = size - 1
    best = 0
    for x in nums:
        cand = x * dp[full ^ x]
        if cand > best:
            best = cand
    return best


def main():
    state = 3670
    check = 0
    for _case in range(200):
        nums = []
        for _i in range(10000):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 4095 + 1)
        ans = max_product_no_common_bits(nums)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
