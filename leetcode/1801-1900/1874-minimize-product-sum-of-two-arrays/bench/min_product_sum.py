#!/usr/bin/env python3
# LeetCode #1874 bench -- Python: the star arm (sort ascending against
# descending, zip, sum) on 100 rounds of 20000 numbers from 1 to 100
# in each array, drawn from the LCG.

def min_product_sum(nums1, nums2):
    return sum(x * y for x, y in zip(sorted(nums1), sorted(nums2, reverse=True)))


def main():
    seed = 1874
    check = 0
    for _ in range(100):
        a = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            a.append(1 + (seed // 65536) % 100)
        b = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            b.append(1 + (seed // 65536) % 100)
        got = min_product_sum(a, b)
        check = (check * 131 + got) % 1000000007
    print(f"100 rounds of 20000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
