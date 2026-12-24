#!/usr/bin/env python3
# LeetCode #3478: Choose K Elements With Maximum
# Sum -- Python mirror of the star arm: sort the
# (nums1, nums2, index) triples by nums1 and sweep,
# holding the swept nums2 values in a min-heap capped
# at k (push, then pop the smallest past k) with a
# running sum; equal-nums1 groups are answered before
# any of them is pushed, so they never see each other.

import heapq


def find_max_sum(nums1, nums2, k):
    pairs = sorted(zip(nums1, nums2, range(len(nums1))))
    ans = [0] * len(nums1)
    heap = []
    heap_sum = 0
    i = 0
    while i < len(pairs):
        j = i
        while j < len(pairs) and pairs[j][0] == pairs[i][0]:
            ans[pairs[j][2]] = heap_sum
            j += 1
        for t in range(i, j):
            heapq.heappush(heap, pairs[t][1])
            heap_sum += pairs[t][1]
            if len(heap) > k:
                heap_sum -= heapq.heappop(heap)
        i = j
    return ans


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    results = [
        find_max_sum([4, 2, 1, 5, 3], [10, 20, 30, 40, 50], 2),
        find_max_sum([2, 2, 2, 2], [3, 1, 2, 3], 1),
        find_max_sum([1], [100], 1),
        find_max_sum([2, 1], [10, 20], 1),
        find_max_sum([1, 2], [10, 20], 1),
        find_max_sum([1, 1, 2], [10, 20, 30], 2),
        find_max_sum([1, 1, 2], [10, 20, 30], 1),
        find_max_sum([3, 1, 2], [30, 10, 20], 2),
        find_max_sum([1, 2, 3, 4], [5, 6, 7, 8], 4),
        find_max_sum([1, 2, 3], [100, 1, 1], 1),
        find_max_sum([5, 4, 3, 2, 1], [50, 40, 30, 20, 10], 2),
        find_max_sum([1, 2, 2, 3], [9, 8, 7, 6], 2),
        find_max_sum([1, 2], [1000000, 1000000], 1),
        find_max_sum([2, 2, 1], [5, 6, 7], 2),
        find_max_sum([1, 3, 2], [4, 5, 6], 3),
    ]
    shown = [x for ans in results for x in ans]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 2000, nums1[i] = (i *
    # 2654435761) % 1000000 + 1, nums2[i] = (i *
    # 2246822519) % 1000000 + 1, k = 100; the line
    # prints the sum of the whole answer vector.
    nums1 = [(i * 2654435761) % 1000000 + 1 for i in range(2000)]
    nums2 = [(i * 2246822519) % 1000000 + 1 for i in range(2000)]
    print(f"big case: {sum(find_max_sum(nums1, nums2, 100))}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..30, k in 1..n, then per
    # element nums1 in 1..8 (a narrow range, so equal
    # nums1 groups are common) and nums2 in 1..1000,
    # drawn in that order. The checksum folds in every
    # answer element in order, each as check = (check
    # * 131 + ans + 1) % 1000000007.
    seed = 3478
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 30
        seed, r = next_random(seed)
        k = 1 + r % n
        nums1 = []
        nums2 = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums1.append(1 + r % 8)
            seed, r = next_random(seed)
            nums2.append(1 + r % 1000)
        for got in find_max_sum(nums1, nums2, k):
            check = fold_check(check, got)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
