# LeetCode #3131 -- the ★ arm's mirror: adding x to every element moves
# the smallest by x too, so x is the smallest of nums2 less the smallest
# of nums1.


def added_integer(nums1, nums2):
    return min(nums2) - min(nums1)


seed = 3131


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 4, 1000000
    pairs = []
    for _ in range(count):
        nums1 = [next_random() % 1001 for _ in range(n)]
        x = next_random() % 1001 - 500
        nums2 = [nums1[n - 1 - i] + x for i in range(n)]
        pairs.append((nums1, nums2))
    check = 0
    for _ in range(25):
        for nums1, nums2 in pairs:
            check = (check * 31 + added_integer(nums1, nums2)) % 1000000007
    print(f"{count} pairs of {n} values, 25 rounds: checksum {check}")


main()
