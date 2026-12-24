#!/usr/bin/env python3
# LeetCode #1983: Widest Pair of Indices With Equal Range Sum --
# Python mirror of the star arm: one scan carrying the prefix
# difference, a dict from each prefix difference to its first
# occurrence (seeded with 0 at index -1).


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_pair(seed, n):
    nums1 = []
    nums2 = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums1.append(r % 2)
        seed, r = next_random(seed)
        nums2.append(r % 2)
    return seed, nums1, nums2


def random_case(seed, max_n):
    seed, r = next_random(seed)
    return random_pair(seed, 1 + r % max_n)


def main():
    shown = [
        widest_pair_equal_range_sum([1, 0, 1, 0], [0, 1, 0, 1]),
        widest_pair_equal_range_sum([1, 0, 0], [0, 0, 0]),
        widest_pair_equal_range_sum([1], [0]),
        widest_pair_equal_range_sum([0], [0]),
        widest_pair_equal_range_sum([0], [1]),
        widest_pair_equal_range_sum([1, 1, 1], [1, 1, 1]),
        widest_pair_equal_range_sum([1, 1, 1], [0, 0, 0]),
        widest_pair_equal_range_sum([0, 0, 0], [1, 1, 1]),
        widest_pair_equal_range_sum([1, 0], [0, 0]),
        widest_pair_equal_range_sum([0, 1], [0, 0]),
        widest_pair_equal_range_sum([1, 1, 0], [0, 0, 1]),
        widest_pair_equal_range_sum([0, 0, 1, 1], [1, 1, 0, 0]),
    ]
    print(" ".join(str(v) for v in shown))
    seed = 1983
    seed, big1, big2 = random_pair(seed, 100000)
    print(f"big arrays: {len(big1)} elements each, widest pair {widest_pair_equal_range_sum(big1, big2)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, nums1, nums2 = random_case(seed, 12)
        got = widest_pair_equal_range_sum(nums1, nums2)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} total width, checksum {check}")


if __name__ == "__main__":
    main()
