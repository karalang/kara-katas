#!/usr/bin/env python3
# LeetCode #3473: Sum of K Subarrays With Length at
# Least M -- Python mirror of the star arm: rolling DP
# over prefix sums, one layer per subarray, with a
# running maximum of prev[p] - prefix[p] over the
# starts p admitted so far.


def max_sum(nums, k, m):
    n = len(nums)
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + nums[i]
    neg = -1000000000000000
    prev = [0] * (n + 1)
    for _t in range(1, k + 1):
        cur = [neg] * (n + 1)
        best = neg
        for i in range(n + 1):
            if i >= m and prev[i - m] > neg // 2:
                best = max(best, prev[i - m] - prefix[i - m])
            if best > neg // 2:
                cur[i] = prefix[i] + best
            if i > 0:
                cur[i] = max(cur[i], cur[i - 1])
        prev = cur
    return prev[n]


def fold_check(check, got):
    # answers can be negative, so fold back into range
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        max_sum([1, 2, -1, 3, 3, 4], 2, 2),
        max_sum([-10, 3, -1, -2], 4, 1),
        max_sum([5], 1, 1),
        max_sum([-5], 1, 1),
        max_sum([5, -1, 5], 1, 1),
        max_sum([5, -1, 5], 2, 1),
        max_sum([5, -1, 5], 1, 3),
        max_sum([-2, -1, -3], 1, 2),
        max_sum([-2, -1, -3], 1, 1),
        max_sum([1, 2, 3, 4], 2, 2),
        max_sum([4, -10, 4, -10, 4], 3, 1),
        max_sum([4, -10, 4, -10, 4], 2, 1),
        max_sum([3, 3, 3, 3], 2, 2),
        max_sum([10, -100, 10, 10], 2, 2),
        max_sum([2, -1, 2, -1, 2], 2, 2),
        max_sum([-10000, 10000], 1, 1),
        max_sum([-10000, 10000], 1, 2),
        max_sum([1, -2, 3, -4, 5], 3, 1),
        max_sum([1, -2, 3, -4, 5], 2, 2),
        max_sum([0, 0, 0], 3, 1),
        max_sum([-1, -2, -3, -4], 2, 2),
        max_sum([7, -3, 7, -3, 7, -3], 2, 3),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 2000 (the constraint maximum),
    # nums[i] = (i * 2654435761) % 21 - 10, k = 1, m = 3.
    nums = [(i * 2654435761) % 21 - 10 for i in range(2000)]
    print(f"big case: {max_sum(nums, 1, 3)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..12, m in 1..3 capped at n,
    # k in 1..n // m, values in -5..5, drawn in that
    # order.
    seed = 3473
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 3
        if m > n:
            m = n
        seed, r = next_random(seed)
        k = 1 + r % (n // m)
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 11 - 5)
        check = fold_check(check, max_sum(nums, k, m))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
