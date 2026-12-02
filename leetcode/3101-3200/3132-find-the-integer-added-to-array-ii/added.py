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


def pair(n, top):
    nums1 = [next_random() % (top + 1) for _ in range(n)]
    first = next_random() % n
    second = (first + 1 + next_random() % (n - 1)) % n
    kept = [nums1[i] for i in range(n) if i != first and i != second]
    low = min(kept)
    high = max(kept)
    x = next_random() % (top + 1 - high + low) - low
    nums2 = [v + x for v in kept]
    for i in range(len(nums2) - 1, 0, -1):
        j = next_random() % (i + 1)
        nums2[i], nums2[j] = nums2[j], nums2[i]
    return nums1, nums2


def main():
    print(f"{minimum_added_integer([4, 20, 16, 12, 8], [14, 18, 10])} {minimum_added_integer([3, 5, 5, 3], [7, 7])}")
    long1, long2 = pair(200, 1000)
    print(f"{minimum_added_integer(long1, long2)}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random() % 38
        top = 1000 if next_random() % 2 == 0 else 9
        nums1, nums2 = pair(n, top)
        x = minimum_added_integer(nums1, nums2)
        total += x
        check = (check * 31 + x) % 1000000007
    print(f"3000 random pairs: sum of x {total}, checksum {check}")


main()
