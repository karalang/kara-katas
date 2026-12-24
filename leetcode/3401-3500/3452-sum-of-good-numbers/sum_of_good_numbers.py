#!/usr/bin/env python3
# LeetCode #3452: Sum of Good Numbers --
# Python mirror of the star arm: mark the losers of each
# distance-k pair. The shifted slices nums[:n-k] and nums[k:]
# line up every pair (nums[i], nums[i+k]) exactly once, so one
# zip pass settles both directions of every comparison (a tie
# marks both), and a second zip pass sums the unmarked. When
# k >= n no pair exists and every element is good.


def sum_of_good_numbers(nums, k):
    n = len(nums)
    if k >= n:
        return sum(nums)
    bad = [False] * n
    for i, (a, b) in enumerate(zip(nums[:n - k], nums[k:])):
        if a <= b:
            bad[i] = True
        if b <= a:
            bad[i + k] = True
    total = 0
    for v, is_bad in zip(nums, bad):
        if not is_bad:
            total += v
    return total


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        sum_of_good_numbers([1, 3, 2, 1, 5, 4], 2),
        sum_of_good_numbers([2, 1], 1),
        sum_of_good_numbers([2, 1, 2], 1),
        sum_of_good_numbers([5, 5, 5, 5], 2),
        sum_of_good_numbers([1, 2, 3, 4], 1),
        sum_of_good_numbers([4, 3, 2, 1], 1),
        sum_of_good_numbers([10, 1, 10, 1], 2),
        sum_of_good_numbers([3, 1, 4, 1, 5], 2),
        sum_of_good_numbers([7, 8], 5),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 10000 values (i % 1000) + 1 for i in
    # 1..10000, with k = 7.
    big = [i % 1000 + 1 for i in range(1, 10001)]
    print(f"big case: sum {sum_of_good_numbers(big, 7)}")
    # 2000 random cases: 2..101 values in 1..1000, k in
    # 1..floor(n / 2).
    seed = 3452
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 100
        seed, r = next_random(seed)
        k = 1 + r % (n // 2)
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        check = fold_check(check, sum_of_good_numbers(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
