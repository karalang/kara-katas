# LeetCode #3729: Count Distinct
# Subarrays Divisible by K in Sorted
# Array -- the star arm mirrored in
# Python. Prefix-remainder frequencies
# count good subarrays by position,
# then each maximal run of equal
# values subtracts the surplus copies
# of its divisible lengths. The output
# is byte-identical to the Kara arms.


def num_good_subarrays(nums, k):
    counts = {0: 1}
    rem = 0
    ans = 0
    for x in nums:
        rem = (rem + x % k) % k
        ans += counts.get(rem, 0)
        counts[rem] = counts.get(rem, 0) + 1
    i = 0
    while i < len(nums):
        j = i + 1
        while j < len(nums) and nums[j] == nums[i]:
            j += 1
        m = j - i
        for h in range(1, m + 1):
            if (h % k) * (nums[i] % k) % k == 0:
                ans -= m - h
        i = j
    return ans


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


def gen_nums(n, rng):
    nums = []
    v = 1 + rng.next() % 5
    nums.append(v)
    for _ in range(1, n):
        v += rng.next() % 3
        nums.append(v)
    return nums


def main():
    cases = [[1, 2, 3], [2, 2, 2, 2, 2, 2], [1, 1, 1], [1, 1, 1], [1, 1, 1], [2, 2, 2], [1], [1], [5], [1, 2, 2, 2], [3, 3, 3, 3], [1, 1, 2, 2, 3, 3], [1000000000, 1000000000], [1, 1000000000], [1, 2, 3, 4, 5], [1, 1, 2, 2], [2, 2, 3, 3], [4, 4, 4, 4], [1, 1, 1, 1], [6, 10, 15]]
    ks = [3, 6, 1, 2, 3, 2, 1, 2, 5, 2, 3, 3, 1000000000, 1000000000, 1, 2, 5, 8, 2, 30]
    print(" ".join(
        str(num_good_subarrays(nums, k))
        for nums, k in zip(cases, ks)))
    rng = Lcg(3729)
    big = 0
    for _ in range(200):
        nums = gen_nums(40, rng)
        k = 1 + rng.next() % 16
        big = fold(big,
                   num_good_subarrays(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3729)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 16
        nums = gen_nums(n, rng)
        k = 1 + rng.next() % 16
        check = fold(check,
                     num_good_subarrays(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
