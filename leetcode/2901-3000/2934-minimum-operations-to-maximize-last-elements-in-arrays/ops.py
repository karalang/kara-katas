# LeetCode #2934: Minimum Operations to Maximize Last Elements in Arrays
# -- the Python mirror of the ★ arm (ops.kara): the kept and the swapped
# last pair, each index fitting as it is, swapped, or not at all.


def swaps_under(nums1, nums2, a, b):
    swaps = 0
    for i in range(len(nums1) - 1):
        if nums1[i] <= a and nums2[i] <= b:
            continue
        if nums2[i] <= a and nums1[i] <= b:
            swaps += 1
        else:
            return None
    return swaps


def min_operations(nums1, nums2):
    n = len(nums1)
    kept = swaps_under(nums1, nums2, nums1[n - 1], nums2[n - 1])
    swapped = swaps_under(nums1, nums2, nums2[n - 1], nums1[n - 1])
    if swapped is not None:
        swapped += 1
    options = [c for c in (kept, swapped) if c is not None]
    return min(options) if options else -1


def main():
    seed = 2934

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{min_operations([1, 2, 7], [4, 5, 3])} {min_operations([2, 3, 4, 5, 9], [8, 8, 4, 4, 4])} {min_operations([1, 5, 4], [2, 5, 3])}")
    up = [1000000000 - 999 + i for i in range(1000)]
    down = [1000000000 - i for i in range(1000)]
    print(f"{min_operations(up, up)} {min_operations(up, down)}")
    none = 0
    check = 0
    for c in range(20003):
        n = 1 + next_random() % 30 if c < 20000 else 1000
        top = [5, 100, 1000000000][next_random() % 3]
        nums1 = []
        for _ in range(n):
            hi = next_random()
            nums1.append(1 + (hi * 32768 + next_random()) % top)
        nums2 = []
        for _ in range(n):
            hi = next_random()
            nums2.append(1 + (hi * 32768 + next_random()) % top)
        if next_random() % 2 == 0:
            nums1[n - 1] = top
        if next_random() % 2 == 0:
            nums2[n - 1] = top
        ops = min_operations(nums1, nums2)
        if ops < 0:
            none += 1
        check = (check * 31 + ops + 1) % 1000000007
    print(f"20003 random pairs: {none} with no way, checksum {check}")


main()
