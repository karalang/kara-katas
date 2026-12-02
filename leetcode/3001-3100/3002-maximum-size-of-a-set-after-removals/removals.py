# LeetCode #3002: Maximum Size of a Set After Removals -- the mirror of
# removals.kara: each side keeps as many of its own values as fit, the
# values both hold fill the rest, and the set never passes n.


def maximum_set_size(nums1, nums2):
    n = len(nums1)
    s1 = set(nums1)
    s2 = set(nums2)
    common = len(s1 & s2)
    only1 = min(len(s1) - common, n // 2)
    only2 = min(len(s2) - common, n // 2)
    return min(only1 + only2 + common, n)


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def big(top):
    hi = next_random()
    return 1 + (hi * 32768 + next_random()) % top


def main():
    first = maximum_set_size([1, 2, 1, 2], [1, 1, 1, 1])
    second = maximum_set_size([1, 2, 3, 4, 5, 6], [2, 3, 2, 3, 2, 3])
    third = maximum_set_size([1, 1, 2, 2, 3, 3], [4, 4, 5, 5, 6, 6])
    print(f"{first} {second} {third}")
    a = list(range(20000))
    b = list(range(20000, 40000))
    ones = [7] * 20000
    print(f"{maximum_set_size(a, b)} {maximum_set_size(a, a)} {maximum_set_size(ones, ones)}")
    SEED[0] = 3002
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 * (1 + next_random() % 100)
        top = [10, 100, 1000000000][next_random() % 3]
        nums1 = [big(top) for _ in range(n)]
        nums2 = [big(top) for _ in range(n)]
        size = maximum_set_size(nums1, nums2)
        total += size
        check = (check * 31 + size) % 1000000007
    print(f"2000 random pairs: sizes {total}, checksum {check}")


main()
