#!/usr/bin/env python3
# LeetCode #3395 bench -- Python: the star arm (fix the
# middle, sweep pair counts over compressed values) on 40
# random arrays from the LCG: 8000..12000 values over 0..7,
# so eight distinct values and the per-middle frequency scan
# is the work. The checksum folds in each answer.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3395
    check = 0
    for _ in range(40):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(r % 8)
        check = (check * 131 + subsequences_with_middle_mode(nums)) % 1000000007
    print(f"40 random cases: checksum {check}")


if __name__ == "__main__":
    main()
