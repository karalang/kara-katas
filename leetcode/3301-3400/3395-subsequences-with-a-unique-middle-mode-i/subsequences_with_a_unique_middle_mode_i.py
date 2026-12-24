#!/usr/bin/env python3
# LeetCode #3395: Subsequences with a Unique Middle Mode I --
# Python mirror of the star arm: fix the middle index, sweep
# it left to right maintaining the value frequencies on each
# side (values compressed to codes by sorting, deduplicating
# and bisecting), take all left-pair/right-pair combinations,
# remove those with zero or one further copy of the middle
# value, and add back the one-copy combinations whose three
# other values are pairwise distinct.

from bisect import bisect_left

MOD = 1000000007


def choose2(x):
    return x * (x - 1) // 2


def subsequences_with_middle_mode(nums):
    n = len(nums)
    if n < 5:
        return 0
    vals = sorted(set(nums))
    codes = [bisect_left(vals, x) for x in nums]
    d = len(vals)
    left = [0] * d
    right = [0] * d
    for i in range(2):
        left[codes[i]] += 1
    for i in range(3, n):
        right[codes[i]] += 1
    ans = 0
    for i in range(2, n - 2):
        a = codes[i]
        la = left[a]
        ra = right[a]
        lo = i - la
        ro = n - 1 - i - ra
        left_sq = 0
        right_sq = 0
        for v in range(d):
            if v != a:
                left_sq += left[v] * left[v]
                right_sq += right[v] * right[v]
        left_pairs = (lo * lo - left_sq) // 2
        right_pairs = (ro * ro - right_sq) // 2
        triple_left = 0
        triple_right = 0
        for v in range(d):
            if v != a:
                triple_left += left[v] * (right_pairs - right[v] * (ro - right[v]))
                triple_right += right[v] * (left_pairs - left[v] * (lo - left[v]))
        cur = (
            choose2(i) * choose2(n - 1 - i)
            - choose2(lo) * choose2(ro)
            - la * lo * choose2(ro)
            - choose2(lo) * ra * ro
            + la * triple_left
            + ra * triple_right
        )
        ans = (ans + cur) % MOD
        left[a] += 1
        right[codes[i + 1]] -= 1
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
        nums.append(r % m - 1)
    return seed, nums


def main():
    shown = [
        subsequences_with_middle_mode([1, 1, 1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 2, 2, 3, 3, 4]),
        subsequences_with_middle_mode([0, 1, 2, 3, 4, 5, 6, 7, 8]),
        subsequences_with_middle_mode([1, 1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 2, 3, 4, 5]),
        subsequences_with_middle_mode([2, 2, 2, 2, 2, 2, 2]),
        subsequences_with_middle_mode([1, 1, 2, 3, 4]),
        subsequences_with_middle_mode([1, 2, 1, 3, 4]),
        subsequences_with_middle_mode([1, 2, 2, 2, 3]),
        subsequences_with_middle_mode([2, 1, 2, 1, 2]),
        subsequences_with_middle_mode([1, 1, 2, 2, 3]),
        subsequences_with_middle_mode([5, 5, 5, 1, 1, 1]),
        subsequences_with_middle_mode(
            [1000000000, -1000000000, 1000000000, 0, 1]),
        subsequences_with_middle_mode([1, 1, 1, 1]),
        subsequences_with_middle_mode([1, 1]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: [1, 2, 1, 3] repeated 15 times (60 values).
    big = [[1, 2, 1, 3][i % 4] for i in range(60)]
    print(f"big case: {subsequences_with_middle_mode(big)}")
    # 2000 random cases: 5..16 values over 1..4 distinct
    # values drawn from -1 upward.
    seed = 3395
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 5 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 4
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, subsequences_with_middle_mode(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
