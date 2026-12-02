# LeetCode #3132 -- the ★ arm's mirror: with both sorted, the smallest of
# nums2 comes from one of nums1's three smallest; the candidates are
# tried from the third smallest down, and the first under which nums2 is
# nums1 shifted with two left out is the least.


def fits(a, b, x):
    j = 0
    skipped = 0
    for v in a:
        if j < len(b) and v + x == b[j]:
            j += 1
        else:
            skipped += 1
            if skipped > 2:
                return False
    return j == len(b)


def minimum_added_integer(nums1, nums2):
    a = sorted(nums1)
    b = sorted(nums2)
    for i in range(2, -1, -1):
        x = b[0] - a[i]
        if fits(a, b, x):
            return x
    raise ValueError("no x fits")


seed = 3132


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n = 3, 1000000
    pairs = []
    for _ in range(count):
        nums1 = [next_random() % 1001 for _ in range(n)]
        first = next_random() % n
        second = (first + 1 + next_random() % (n - 1)) % n
        x = next_random() % 1001 - 500
        nums2 = [nums1[i] + x for i in range(n - 1, -1, -1) if i != first and i != second]
        pairs.append((nums1, nums2))
    check = 0
    for _ in range(2):
        for nums1, nums2 in pairs:
            check = (check * 31 + minimum_added_integer(nums1, nums2)) % 1000000007
    print(f"{count} pairs of {n} values, 2 rounds: checksum {check}")


main()
