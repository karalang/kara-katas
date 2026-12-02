# LeetCode #3002: Maximum Size of a Set After Removals -- the bench: 50
# pairs of 2 * 10^4 numbers, LeetCode's most, up to 10^4 or 10^9,
# answered 50 times by ★.


def maximum_set_size(nums1, nums2):
    n = len(nums1)
    s1 = set(nums1)
    s2 = set(nums2)
    common = sum(1 for x in s1 if x in s2)
    only1 = min(len(s1) - common, n // 2)
    only2 = min(len(s2) - common, n // 2)
    return min(only1 + only2 + common, n)


SEED = [3002]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def big(top):
    hi = next_random()
    return 1 + (hi * 32768 + next_random()) % top


def main():
    count, rounds = 50, 50
    cases = []
    for c in range(count):
        top = 10000 if c % 2 == 0 else 1000000000
        nums1 = [big(top) for _ in range(20000)]
        nums2 = [big(top) for _ in range(20000)]
        cases.append((nums1, nums2))
    check = 0
    for rnd in range(rounds):
        for nums1, nums2 in cases:
            check = (check * 31 + maximum_set_size(nums1, nums2) + rnd) % 1000000007
    print(f"{count} pairs of 20000 numbers, {rounds} rounds: checksum {check}")


main()
