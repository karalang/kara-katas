# LeetCode #3162 -- mirror of the ★ arm (a_pairs.kara): every pair tried,
# good when nums1[i] is a multiple of nums2[j] k.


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
    fifties = [50] * 50
    ones = [1] * 50
    answers = [
        number_of_pairs([1, 3, 4], [1, 3, 4], 1),
        number_of_pairs([1, 2, 4, 12], [2, 4], 3),
        number_of_pairs(fifties, fifties, 1),
        number_of_pairs(fifties, ones, 50),
    ]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3162]
    total = 0
    check = 0
    for t in range(20000):
        n = 1 + next_random(seed) % 50
        m = 1 + next_random(seed) % 50
        nums1 = [1 + next_random(seed) % 50 for _ in range(n)]
        nums2 = [1 + next_random(seed) % 50 for _ in range(m)]
        k = 1 + next_random(seed) % (50 if t % 4 == 3 else 4)
        pairs = number_of_pairs(nums1, nums2, k)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"20000 random cases: {total} good pairs, checksum {check}")


main()
