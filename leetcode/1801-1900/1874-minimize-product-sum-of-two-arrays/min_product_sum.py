#!/usr/bin/env python3
# LeetCode #1874: Minimize Product Sum of Two Arrays -- Python mirror
# of the star arm: one array sorted ascending, the other descending,
# zipped and summed.

def min_product_sum(nums1, nums2):
    return sum(x * y for x, y in zip(sorted(nums1), sorted(nums2, reverse=True)))


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536

def drawn(n, hi, seed):
    vals = []
    for _ in range(n):
        seed, r = next_random(seed)
        vals.append(1 + r % hi)
    return vals, seed


def main():
    shown = [
        min_product_sum([5, 3, 4, 2], [4, 2, 2, 5]),
        min_product_sum([2, 1, 4, 5, 7], [3, 2, 4, 8, 6]),
        min_product_sum([1], [10]),
        min_product_sum([3, 1, 2], [3, 1, 2]),
        min_product_sum([1, 2], [1, 2]),
        min_product_sum([2, 2], [3, 3]),
    ]
    print(" ".join(str(k) for k in shown))
    seed = 1874
    big1, seed = drawn(100000, 100, seed)
    big2, seed = drawn(100000, 100, seed)
    print(f"100000 numbers: {min_product_sum(big1, big2)}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 7
        a, seed = drawn(n, 9, seed)
        b, seed = drawn(n, 9, seed)
        got = min_product_sum(a, b)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")


if __name__ == "__main__":
    main()
