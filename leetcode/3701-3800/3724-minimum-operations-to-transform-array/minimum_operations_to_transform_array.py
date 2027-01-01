# LeetCode #3724: Minimum Operations
# to Transform Array -- the star arm
# mirrored in Python. One pass over
# the pairs: interval widths, the
# forced append, and the nearest
# endpoint distance unless some
# travel interval covers nums2[n].
# The output is byte-identical to the
# Kara arms.


def min_operations(nums1, nums2):
    n = len(nums1)
    target = nums2[n]
    total = 1
    covered = False
    extra = 1000000000
    for i in range(n):
        lo = min(nums1[i], nums2[i])
        hi = max(nums1[i], nums2[i])
        total += hi - lo
        if lo <= target <= hi:
            covered = True
        extra = min(extra,
                    abs(nums1[i] - target))
        extra = min(extra,
                    abs(nums2[i] - target))
    if not covered:
        total += extra
    return total


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_nums(length, bound, rng):
    return [1 + rng.next() % bound
            for _ in range(length)]


def main():
    cases = [([2, 8], [1, 7, 3]), ([1, 3, 6], [2, 4, 5, 3]), ([2], [3, 4]), ([5], [5, 5]), ([5], [5, 9]), ([5], [5, 1]), ([1], [10, 5]), ([10], [1, 5]), ([1], [10, 10]), ([1], [10, 1]), ([1, 2], [3, 4, 10]), ([8, 9], [7, 6, 1]), ([1, 100], [2, 3, 50]), ([4, 2, 1, 2], [2, 1, 5, 2, 3]), ([3], [5, 4]), ([2, 8], [4, 7, 10]), ([2, 8], [4, 7, 3]), ([1, 1, 1], [1, 1, 1, 2]), ([100000], [1, 50000]), ([1], [100000, 100000]), ([6, 6], [6, 6, 6]), ([9, 1], [1, 9, 5]), ([7, 7, 7], [8, 8, 8, 100]), ([50, 51], [49, 52, 50])]
    print(" ".join(
        str(min_operations(a, b))
        for a, b in cases))
    rng = Lcg(3724)
    big = 0
    for _ in range(200):
        nums1 = gen_nums(18, 10, rng)
        nums2 = gen_nums(19, 10, rng)
        big = fold(big,
                   min_operations(nums1, nums2))
    print(f"big case: checksum {big}")
    rng = Lcg(3724)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 12
        nums1 = gen_nums(length, 8, rng)
        nums2 = gen_nums(length + 1, 8, rng)
        check = fold(check,
                     min_operations(nums1, nums2))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
