#!/usr/bin/env python3
# LeetCode #3409 bench -- Python: the star arm (DP by
# value and difference with a suffix maximum over the
# difference, dp[v][d] the longest valid subsequence
# ending at a seen v with last difference at least d,
# stored flat as dp[v * 300 + d]) on 8 queries from the
# LCG, each of length 10000 with values in 1..300, so
# every call sweeps 10000 * 300 difference states. The
# checksum folds in each answer.


def longest_subsequence(nums):
    dp = [0] * (301 * 300)
    ans = 0
    for x in nums:
        suffix = 0
        row = x * 300
        for d in range(299, -1, -1):
            best = 0
            if x - d >= 1:
                cand = dp[(x - d) * 300 + d]
                if cand > best:
                    best = cand
            if x + d <= 300:
                cand = dp[(x + d) * 300 + d]
                if cand > best:
                    best = cand
            cur = best + 1 if best > 0 else 0
            if cur > suffix:
                suffix = cur
            val = suffix if suffix > 1 else 1
            if val > dp[row + d]:
                dp[row + d] = val
        ans = max(ans, suffix, 1)
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3409
    check = 0
    for _ in range(8):
        nums = []
        for _i in range(10000):
            seed, r = next_random(seed)
            nums.append(1 + r % 300)
        check = (check * 131 + longest_subsequence(nums)) % 1000000007
    print(f"8 queries: checksum {check}")


if __name__ == "__main__":
    main()
