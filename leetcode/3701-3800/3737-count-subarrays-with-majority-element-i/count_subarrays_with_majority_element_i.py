# LeetCode #3737: Count Subarrays
# With Majority Element I -- the star
# arm mirrored in Python. Map target
# to +1 and everything else to -1; a
# subarray has target in strict
# majority exactly when its mapped sum
# is positive, i.e. when the prefix sum
# at its right end exceeds the one at
# its left end. Sweep the prefixes
# left to right, querying a Fenwick
# tree over the shifted range [-n, n]
# for the number of earlier prefixes
# strictly below the current one
# before inserting it. The output is
# byte-identical to the Kara arms.


def count_subarrays_with_majority_element_i(nums, target):
    n = len(nums)
    bit = [0] * (2 * n + 4)
    offset = n + 1

    def bit_add(idx):
        i = idx
        while i < len(bit):
            bit[i] += 1
            i += i & -i

    def bit_sum(idx):
        i = idx
        total = 0
        while i > 0:
            total += bit[i]
            i -= i & -i
        return total

    pref = 0
    ans = 0
    bit_add(pref + offset)
    for x in nums:
        pref += 1 if x == target else -1
        ans += bit_sum(pref + offset - 1)
        bit_add(pref + offset)
    return ans


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_biased(n, rng):
    nums = []
    for _ in range(n):
        k = rng.next() % 4
        if k < 2:
            nums.append(2)
        elif k == 2:
            nums.append(1)
        else:
            nums.append(3)
    return nums


def gen_small(n, rng):
    return [1 + rng.next() % 3
            for _ in range(n)]


def main():
    cases = [([1, 2, 2, 3], 2),
             ([1, 1, 1, 1], 1),
             ([1, 2, 3], 4),
             ([], 1),
             ([2], 2),
             ([2], 3),
             ([1, 2], 2),
             ([2, 1], 2),
             ([2, 2, 1], 2),
             ([1, 2, 1], 2),
             ([2, 1, 2], 2),
             ([1, 1, 2, 2], 2),
             ([2, 1, 1, 2], 2),
             ([3, 3, 3], 3),
             ([1000000000, 1, 1000000000],
              1000000000),
             ([-5, 2, -5], 2),
             ([2, 2, 2, 1, 1], 2),
             ([1, 2, 2, 1, 2], 2),
             ([2, 1, 2, 1, 2, 1], 2),
             ([1, 2, 1, 2, 1, 2], 2),
             ([2, 2, 1, 1, 2, 2], 2),
             ([1, 1, 1, 2, 2, 2], 2)]
    print(",".join(
        str(count_subarrays_with_majority_element_i(nums, t))
        for nums, t in cases))
    rng = Lcg(3737)
    big = 0
    for _ in range(200):
        nums = gen_biased(120, rng)
        big = fold(
            big,
            count_subarrays_with_majority_element_i(nums, 2))
    print(f"big case: checksum {big}")
    rng = Lcg(3737)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 12
        nums = gen_small(n, rng)
        target = 1 + rng.next() % 4
        check = fold(
            check,
            count_subarrays_with_majority_element_i(nums, target))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
