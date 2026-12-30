#!/usr/bin/env python3
# Bench for LeetCode #3685: the star arm on 64
# cases generated in the loop. The LCG seeded
# 3685 -- state = (state * 1103515245 + 12345)
# % 2147483648 -- continues across cases, and
# each case is 200 elements, each element
# state % 200 + 1 after one LCG step, so
# values span 1..200. Each case answers all
# 200 caps for k = 500 by sorting once and
# sweeping the cap upward with an incremental
# subset-sum table over the elements below the
# cap plus a residue check over the capped
# count, and every output entry folds into the
# sink as 1 for true and 0 for false, check =
# (check * 131 + x) % 1000000007. Generation
# is inside the timed region for every
# implementation. Prints "64 cases: checksum
# N".
#


def subsequence_capping(nums, k):
    n = len(nums)
    vals = sorted(nums)
    dp = [False] * (k + 1)
    dp[0] = True
    out = []
    p = 0
    for x in range(1, n + 1):
        while p < n and vals[p] < x:
            v = vals[p]
            if 1 <= v <= k:
                for s in range(k, v - 1, -1):
                    if dp[s - v]:
                        dp[s] = True
            p += 1
        capped = n - p
        ans = False
        t = 0
        while t <= capped and t * x <= k:
            if dp[k - t * x]:
                ans = True
            t += 1
        out.append(ans)
    return out


def main():
    state = 3685
    check = 0
    for _case in range(64):
        nums = []
        for _i in range(200):
            state = (state * 1103515245
                     + 12345) % 2147483648
            nums.append(state % 200 + 1)
        out = subsequence_capping(nums, 500)
        for b in out:
            check = (check * 131
                     + (1 if b else 0)) \
                % 1000000007
    print(f"64 cases: checksum {check}")


if __name__ == "__main__":
    main()
