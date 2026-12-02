# LeetCode #2934: Minimum Operations to Maximize Last Elements in Arrays
# -- the bench's Python mirror (ops.kara here): the ★ arm, the kept and
# the swapped last pair, over the same 4000 pairs.

seed = 2934


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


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
    count, rounds = 4000, 8
    cases = []
    for _ in range(count):
        nums1 = []
        for _ in range(1000):
            hi = next_random()
            nums1.append(1 + (hi * 32768 + next_random()) % 999999000)
        nums2 = []
        for _ in range(1000):
            hi = next_random()
            nums2.append(1 + (hi * 32768 + next_random()) % 999999000)
        nums1[999] = 999999000 + next_random() % 1000
        nums2[999] = 999999000 + next_random() % 1000
        cases.append((nums1, nums2))
    check = 0
    for rnd in range(rounds):
        for nums1, nums2 in cases:
            check = (check * 31 + min_operations(nums1, nums2) + 1 + rnd) % 1000000007
    print(f"{count} pairs of 1000, {rounds} rounds: checksum {check}")


main()
