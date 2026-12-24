#!/usr/bin/env python3
# LeetCode #3400: Maximum Number of Matching Indices After
# Right Shifts -- Python mirror of the star arm: an element
# at index i of nums1 lands on index j of nums2 after
# k = (j - i) % n right shifts, so every equal-valued pair
# votes for that shift and the answer is the largest vote
# total. A dict from each value to its indices in nums2
# means only equal pairs are visited.


def maximum_matching_indices(nums1, nums2):
    n = len(nums1)
    pos = {}
    for j, v in enumerate(nums2):
        pos.setdefault(v, []).append(j)
    counts = {}
    for i, v in enumerate(nums1):
        for j in pos.get(v, []):
            k = (j - i) % n
            counts[k] = counts.get(k, 0) + 1
    return max(counts.values(), default=0)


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
        maximum_matching_indices([3, 1, 2, 3, 1, 2], [1, 2, 3, 1, 2, 3]),
        maximum_matching_indices([1, 4, 2, 5, 3, 1], [2, 3, 1, 2, 4, 6]),
        maximum_matching_indices([], []),
        maximum_matching_indices([5], [5]),
        maximum_matching_indices([5], [6]),
        maximum_matching_indices([1, 2, 3], [1, 2, 3]),
        maximum_matching_indices([1, 2, 3], [2, 3, 1]),
        maximum_matching_indices([1, 2, 3], [3, 1, 2]),
        maximum_matching_indices([1, 1, 1], [1, 1, 1]),
        maximum_matching_indices([1, 1, 2], [1, 2, 1]),
        maximum_matching_indices([1, 4, 2, 3], [1, 3, 2, 4]),
        maximum_matching_indices([1, 1, 2, 3], [1, 3, 3, 2]),
        maximum_matching_indices([1, 2], [2, 1]),
        maximum_matching_indices([1, 2, 3, 4], [5, 6, 7, 8]),
        maximum_matching_indices([2, 2, 1], [2, 1, 2]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: length 3000, nums1[i] = i % 100 + 1 and
    # nums2[i] = (i + 37) % 100 + 1; 63 right shifts align
    # every index, so the answer is 3000.
    big1 = [i % 100 + 1 for i in range(3000)]
    big2 = [(i + 37) % 100 + 1 for i in range(3000)]
    print(f"big case: {maximum_matching_indices(big1, big2)}")
    # 2000 random cases: length 1..60, values from 1..=m
    # for m in 1..10, both arrays from the same LCG stream.
    seed = 3400
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 60
        seed, r = next_random(seed)
        m = 1 + r % 10
        seed, nums1 = random_nums(seed, n, m)
        seed, nums2 = random_nums(seed, n, m)
        check = fold_check(check, maximum_matching_indices(nums1, nums2))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
