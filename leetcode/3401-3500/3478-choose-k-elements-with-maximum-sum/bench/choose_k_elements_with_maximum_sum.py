#!/usr/bin/env python3
# LeetCode #3478 bench -- Python: the star arm (sort
# by nums1, sweep with a min-heap of the k largest
# swept nums2 and a running sum, equal nums1
# answered as a group before pushing) on 20 random
# cases of n = 100000, k = 1000, nums1 and nums2
# values in 1..1000000 from the LCG (per element
# nums1 drawn, then nums2). The checksum folds in
# every answer element in order, each as check =
# (check * 131 + ans + 1) % 1000000007.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3478
    check = 0
    for _c in range(20):
        nums1 = []
        nums2 = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums1.append(1 + r % 1000000)
            seed, r = next_random(seed)
            nums2.append(1 + r % 1000000)
        for got in find_max_sum(nums1, nums2, 1000):
            check = (check * 131 + got + 1) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
