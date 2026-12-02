# LeetCode #3162 -- the ★ arm in Python: every pair tried, good when
# nums1[i] is a multiple of nums2[j] k.


def number_of_pairs(nums1, nums2, k):
    good = 0
    for a in nums1:
        for b in nums2:
            if a % (b * k) == 0:
                good += 1
    return good


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3162]
    cases = []
    for _ in range(40000):
        nums1 = [1 + next_random(seed) % 50 for _ in range(50)]
        nums2 = [1 + next_random(seed) % 50 for _ in range(50)]
        k = 1 + next_random(seed) % 4
        cases.append((nums1, nums2, k))
    total = 0
    check = 0
    for nums1, nums2, k in cases:
        pairs = number_of_pairs(nums1, nums2, k)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"40000 cases of 50 and 50 values: {total} good pairs, checksum {check}")


main()
