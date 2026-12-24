#!/usr/bin/env python3
# LeetCode #3420: Count Non-Decreasing Subarrays
# After K Operations -- Python mirror of the star
# arm: a sliding window swept from the right, held
# as monotonic blocks (value, count) in a deque,
# front to back the strictly increasing
# prefix-maximum levels of the window. Prepending
# x merges every front block at level <= x into
# one block at level x, charging the raise per
# element; shrinking from the right drops the
# last element's deficit below the back block's
# level. The furthest affordable right end never
# moves right as the left end decreases.

from collections import deque


def count_non_decreasing_subarrays_after_k_operations(nums, k):
    if not nums:
        return 0
    n = len(nums)
    blocks = deque()
    cost = 0
    r = n - 1
    ans = 0
    for l in range(n - 1, -1, -1):
        x = nums[l]
        merged = 1
        while blocks and blocks[0][0] <= x:
            value, count = blocks.popleft()
            cost += (x - value) * count
            merged += count
        blocks.appendleft((x, merged))
        while cost > k and r >= l:
            value, count = blocks[-1]
            cost -= value - nums[r]
            if count == 1:
                blocks.pop()
            else:
                blocks[-1] = (value, count - 1)
            r -= 1
        if r >= l:
            ans += r - l + 1
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        count_non_decreasing_subarrays_after_k_operations([6, 3, 1, 2, 4, 4], 7),
        count_non_decreasing_subarrays_after_k_operations([6, 3, 1, 3, 6], 4),
        count_non_decreasing_subarrays_after_k_operations([], 0),
        count_non_decreasing_subarrays_after_k_operations([5], 0),
        count_non_decreasing_subarrays_after_k_operations([5, 5, 5], 0),
        count_non_decreasing_subarrays_after_k_operations([1, 2, 3, 4], 0),
        count_non_decreasing_subarrays_after_k_operations([4, 3, 2, 1], 0),
        count_non_decreasing_subarrays_after_k_operations([4, 3, 2, 1], 10),
        count_non_decreasing_subarrays_after_k_operations([2, 1], 1),
        count_non_decreasing_subarrays_after_k_operations([3, 1, 2], 1),
        count_non_decreasing_subarrays_after_k_operations([1, 3, 2], 1),
        count_non_decreasing_subarrays_after_k_operations([10, 1, 1, 1], 9),
        count_non_decreasing_subarrays_after_k_operations([1000000000, 1], 999999998),
        count_non_decreasing_subarrays_after_k_operations([2, 2, 1, 2], 1),
        count_non_decreasing_subarrays_after_k_operations([5, 4, 3, 2, 1], 3),
        count_non_decreasing_subarrays_after_k_operations([1, 1, 2, 1, 2], 0),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 500 values v = (37i + 11) % 100
    # with k = 500.
    big = [(37 * i + 11) % 100 for i in range(500)]
    print(f"big case: {count_non_decreasing_subarrays_after_k_operations(big, 500)}")
    # 2000 random cases: n in 1..12, k in 0..10,
    # values in 0..6.
    seed = 3420
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, r = next_random(seed)
        k = r % 11
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 7)
        check = fold_check(check, count_non_decreasing_subarrays_after_k_operations(nums, k))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
