#!/usr/bin/env python3
# LeetCode #1983 bench -- Python: the star arm (prefix difference, first occurrence in a map) on
# 100 rounds of 50000-element biased binary pairs from the LCG:
# each step's difference is +1 twice as often as -1, so the prefix
# difference drifts and visits O(n) distinct values -- a fair-coin
# pair would keep it within O(sqrt(n)) values and the map would
# stay tiny, measuring hits on a handful of keys instead of
# first-occurrence inserts and probes over a growing map.


def widest_pair_equal_range_sum(nums1, nums2):
    first = {0: -1}
    diff = 0
    best = 0
    for i in range(len(nums1)):
        diff += nums1[i] - nums2[i]
        if diff in first:
            if i - first[diff] > best:
                best = i - first[diff]
        else:
            first[diff] = i
    return best


def bench_case(seed, n):
    nums1 = []
    nums2 = []
    for _ in range(n):
        seed = (seed * 1103515245 + 12345) % 2147483648
        if (seed // 65536) % 3 == 0:
            nums1.append(0)
            nums2.append(1)
        else:
            nums1.append(1)
            nums2.append(0)
    return seed, nums1, nums2


def main():
    seed = 1983
    check = 0
    for _ in range(100):
        seed, nums1, nums2 = bench_case(seed, 50000)
        got = widest_pair_equal_range_sum(nums1, nums2)
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 50000 biased pairs: checksum {check}")


if __name__ == "__main__":
    main()
