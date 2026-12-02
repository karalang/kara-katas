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


def pair(n):
    nums1 = [next_random() % 1001 for _ in range(n)]
    low = min(nums1)
    high = max(nums1)
    x = next_random() % (1001 - high + low) - low
    nums2 = [v + x for v in nums1]
    for i in range(n - 1, 0, -1):
        j = next_random() % (i + 1)
        nums2[i], nums2[j] = nums2[j], nums2[i]
    return nums1, nums2


def main():
    print(f"{added_integer([2, 6, 4], [9, 7, 5])} {added_integer([10], [5])} {added_integer([1, 1, 1, 1], [1, 1, 1, 1])}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 100
        nums1, nums2 = pair(n)
        x = added_integer(nums1, nums2)
        total += x
        check = (check * 31 + x) % 1000000007
    print(f"3000 random pairs: sum of x {total}, checksum {check}")


main()
