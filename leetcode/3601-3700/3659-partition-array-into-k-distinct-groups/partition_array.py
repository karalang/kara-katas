#!/usr/bin/env python3
# LeetCode #3659: Partition Array Into
# K-Distinct Groups -- Python mirror of
# the star arm. A partition has
# g = n / k groups, so k must divide n
# and no value can occur more than g
# times; both conditions together are
# sufficient, by dealing the elements,
# grouped by value, cyclically into
# the g groups. Counting frequencies
# in a dict and comparing the largest
# count against the group count
# therefore decides the problem. An
# empty array, k < 1, and k > n answer
# False. The output is byte-identical
# to the Kara arms.


def partition_array(nums, k):
    n = len(nums)
    if k < 1 or n == 0 or n % k != 0:
        return False
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    return max(counts.values()) <= n // k


def bit(ans):
    return 1 if ans else 0


def fold(check, ans):
    return (check * 131 + bit(ans)) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    k = 1 + (t * 7) % 5
    nums = [1 + (i * 5 + t * 3 + i * t) % 6
            for i in range(10)]
    return nums, k


def random_case(rng):
    n = 1 + rng.next() % 11
    k = 1 + rng.next() % 6
    nums = [1 + rng.next() % 5
            for _ in range(n)]
    return nums, k


def main():
    cases = [
        ([1, 2, 3, 4], 2),
        ([3, 5, 2, 2], 2),
        ([1, 5, 2, 3], 3),
        ([1], 1),
        ([1, 1], 1),
        ([1, 1], 2),
        ([1, 2], 2),
        ([1, 1, 2, 2], 2),
        ([1, 1, 1, 2], 2),
        ([1, 1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([1, 1, 2], 3),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 1, 2, 2, 3, 3], 3),
        ([1, 1, 1, 2, 2, 2], 3),
        ([1, 1, 1, 1], 2),
        ([1, 1, 1, 1], 1),
        ([5, 5, 5], 3),
        ([1, 2, 3, 4], 4),
        ([1, 1, 2, 3], 4),
        ([1, 2, 3, 4, 5], 2),
        ([1, 2, 1, 2, 1, 2], 2),
        ([1, 2, 1, 2, 1, 2], 3),
        ([7, 7, 8, 8, 9, 9, 10, 10], 4),
        ([7, 7, 7, 8, 9, 10, 11, 12], 4),
        ([100000, 99999, 100000, 99999], 2),
    ]
    print(" ".join(str(bit(partition_array(nums, k)))
                   for nums, k in cases))
    big = 0
    for t in range(200):
        nums, k = big_case(t)
        big = fold(big, partition_array(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3659)
    check = 0
    for _ in range(1000):
        nums, k = random_case(rng)
        check = fold(check,
                     partition_array(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
