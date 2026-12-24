#!/usr/bin/env python3
# LeetCode #3400 bench -- Python: the star arm (count offset
# votes: each equal pair (i, j) votes for shift
# (j - i) % n, via a value-to-indices dict) on 500 random
# array pairs from the LCG: length 2000..2500, values in
# 0..32767, so equal pairs are sparse (about n^2/32768 per
# case) and the work is building the index dict. The
# checksum folds in each answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3400
    check = 0
    for _ in range(500):
        seed, r = next_random(seed)
        n = 2000 + r % 501
        nums1 = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums1.append(r)
        nums2 = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums2.append(r)
        check = (check * 131 + maximum_matching_indices(nums1, nums2)) % 1000000007
    print(f"500 random cases: checksum {check}")


if __name__ == "__main__":
    main()
