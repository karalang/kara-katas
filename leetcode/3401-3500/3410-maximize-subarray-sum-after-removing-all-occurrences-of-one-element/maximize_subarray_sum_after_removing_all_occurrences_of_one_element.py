#!/usr/bin/env python3
# LeetCode #3410: Maximize Subarray Sum After Removing
# All Occurrences of One Element -- Python mirror of the
# star arm: one prefix sweep with an adjusted minimum
# prefix. Only deleting a negative value can beat doing
# nothing, so the candidates are the plain maximum
# subarray and, for each negative x, the maximum
# subarray with every x removed. `modified_min` is the
# minimum, over every negative x seen so far, of (the
# count of x so far) * x plus the smallest adjusted
# prefix before it -- the adjusted prefix at i being the
# plain prefix with the x's up to i removed -- and also
# of 0 and the plain minimum prefix, which it never
# exceeds. The per-value state is (count, stored), with
# `stored` maintained by `min(stored, min_prefix) + x`
# at each occurrence of x. Seeding the answer with the
# largest element covers the all-negative and
# single-distinct-value edges.


def max_subarray_sum(nums):
    if not nums:
        return 0
    ans = max(nums)
    prefix = 0
    min_prefix = 0
    modified_min = 0
    seen = {}
    for num in nums:
        prefix += num
        if prefix - modified_min > ans:
            ans = prefix - modified_min
        if num < 0:
            count, stored = seen.get(num, (0, 0))
            count += 1
            stored = min(stored, min_prefix) + num
            modified_min = min(modified_min, count * num, stored)
            seen[num] = (count, stored)
        if prefix < min_prefix:
            min_prefix = prefix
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
        nums.append(-m + r % (2 * m + 1))
    return seed, nums


def main():
    shown = [
        max_subarray_sum([-3, 2, -2, -1, 3, -2, 3]),
        max_subarray_sum([1, 2, 3, 4]),
        max_subarray_sum([]),
        max_subarray_sum([-5]),
        max_subarray_sum([5]),
        max_subarray_sum([-1, -1, -1]),
        max_subarray_sum([3, 3, 3]),
        max_subarray_sum([0, 0, 0]),
        max_subarray_sum([-4, -2, -7]),
        max_subarray_sum([5, -2, 5]),
        max_subarray_sum([1, -1, 1, -1, 1]),
        max_subarray_sum([10, -5, -5, 10]),
        max_subarray_sum([-10, 100, -10, 100]),
        max_subarray_sum([3, -1, 2, -1, 3]),
        max_subarray_sum([4, -1, -2, 4]),
        max_subarray_sum([-2, -1, 3, 1, 1, 0, -2, -2, 2, 3]),
        max_subarray_sum([1000000, -1000000, 1000000]),
        max_subarray_sum([-1000000, -1000000]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: 2000 alternating 5, -3, so deleting
    # every -3 joins a thousand 5s.
    big = [5 if i % 2 == 0 else -3 for i in range(2000)]
    print(f"big case: {max_subarray_sum(big)}")
    # 2000 random cases: length 1..12, values from
    # -m..=m for m in 1..5, with frequent repeats of the
    # negative values whose deletion is in play.
    seed = 3410
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        m = 1 + r % 5
        seed, nums = random_nums(seed, n, m)
        check = fold_check(check, max_subarray_sum(nums))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
