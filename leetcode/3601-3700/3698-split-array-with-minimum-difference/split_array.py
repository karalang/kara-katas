# LeetCode #3698: Split Array With Minimum
# Difference -- the star arm mirrored in
# Python. Given an array nums, split it into
# exactly two non-empty subarrays, left
# strictly increasing and right strictly
# decreasing, and return the minimum possible
# absolute difference of their sums, or -1
# when no valid split exists. The valid left
# lengths form the interval [right_min,
# left_max] between the falling run from the
# end and the rising run from the start, at
# most two lengths, each priced as
# |total - 2*pref|. The output is
# byte-identical to the Kara arms.
#


def split_array(nums):
    n = len(nums)
    if n < 2:
        return -1
    left_max = 1
    while (left_max < n
           and nums[left_max - 1]
           < nums[left_max]):
        left_max += 1
    right_min = n - 1
    while (right_min > 0
           and nums[right_min - 1]
           > nums[right_min]):
        right_min -= 1
    lo = max(right_min, 1)
    hi = min(left_max, n - 1)
    if lo > hi:
        return -1
    total = sum(nums)
    pref = sum(nums[:lo])
    best = abs(total - 2 * pref)
    for length in range(lo + 1, hi + 1):
        pref += nums[length - 1]
        best = min(best, abs(total - 2 * pref))
    return best


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    n = 200
    peak = n // 3 + rng.next() % (n // 3)
    nums = []
    for i in range(n):
        jitter = rng.next() % 2
        if i < peak:
            nums.append((i + 1) * 3 + jitter)
        elif i > peak:
            nums.append((n - i) * 3 + jitter)
        else:
            nums.append(3 * max(peak, n - peak)
                        + 10 + jitter)
    return nums


def random_case(rng):
    n = 2 + rng.next() % 11
    return [1 + rng.next() % 6
            for _ in range(n)]


def main():
    cases = [
        [1, 3, 2],
        [1, 2, 4, 3],
        [3, 1, 2],
        [],
        [5],
        [2, 1],
        [1, 2],
        [2, 2],
        [1, 1, 1],
        [3, 2, 1],
        [1, 2, 3],
        [1, 4, 6, 3, 1],
        [2, 5, 1, 3],
        [1, 3, 3, 1],
        [1, 3, 2, 2],
        [2, 2, 1],
        [1, 2, 2, 1],
        [5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 2, 1],
        [10, 1, 2],
        [2, 1, 2],
        [100000, 1],
        [1, 10000000000, 1],
        [0, 0],
        [-5, -1, -3],
        [4, 4, 4, 4],
        [1, 5, 4, 3, 2],
        [2, 3, 4, 3, 2, 1],
        [7, 7, 6, 5],
    ]
    print(" ".join(str(split_array(nums))
                   for nums in cases))
    rng = Lcg(3698)
    big = 0
    for _ in range(200):
        big = fold(big,
                   split_array(big_case(rng)) + 1)
    print(f"big case: checksum {big}")
    rng = Lcg(3698)
    check = 0
    for _ in range(1000):
        check = fold(
            check,
            split_array(random_case(rng)) + 1)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
