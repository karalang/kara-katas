#!/usr/bin/env python3
# LeetCode #3409: Longest Subsequence With Decreasing
# Adjacent Difference -- Python mirror of the star arm:
# DP by value and difference with a suffix maximum over
# the difference. dp[v][d] is the longest valid
# subsequence ending at an already-seen occurrence of
# value v whose last adjacent difference is at least d
# (a lone seen value counts as 1 at every d). For the
# current x, walking d from 299 down maintains the
# suffix maximum of the exact-difference candidates
# from predecessors x - d and x + d, and dp[x][d] is
# raised to it in place; d = 0, the only predecessor in
# row x itself, is read before it is written, last. The
# table is stored flat as dp[v * 300 + d].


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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, m):
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % m)
    return seed, nums


def main():
    shown = [
        longest_subsequence([16, 6, 3]),
        longest_subsequence([6, 5, 3, 4, 2, 1]),
        longest_subsequence([10, 20, 10, 19, 10, 20]),
        longest_subsequence([]),
        longest_subsequence([42]),
        longest_subsequence([1, 300]),
        longest_subsequence([300, 1]),
        longest_subsequence([7, 7, 7, 7]),
        longest_subsequence([1, 2, 3, 4, 5]),
        longest_subsequence([5, 4, 3, 2, 1]),
        longest_subsequence([1, 10, 2, 9, 3, 8]),
        longest_subsequence([10, 1, 9, 2, 8, 3]),
        longest_subsequence([1, 100, 2, 3, 4]),
        longest_subsequence([3, 1, 2]),
        longest_subsequence([1, 3, 2]),
        longest_subsequence([2, 1, 3]),
        longest_subsequence([300, 1, 300, 1]),
        longest_subsequence([1, 1, 2, 2, 3, 3]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 1000 alternating extremes, so every
    # adjacent difference is 299 and the whole array is
    # valid.
    big = [1 if i % 2 == 0 else 300 for i in range(1000)]
    print(f"big case: {longest_subsequence(big)}")
    # 2000 random cases: length 2..13, values from
    # 1..=m for m in 1..6, small enough for the brute
    # arm to enumerate and with frequent equal values
    # and small differences.
    seed = 3409
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, longest_subsequence(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
