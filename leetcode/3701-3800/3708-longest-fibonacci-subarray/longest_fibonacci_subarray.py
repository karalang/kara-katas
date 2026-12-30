# LeetCode #3708: Longest Fibonacci
# Subarray -- the star arm mirrored in
# Python. One scan keeping cur, the
# length of the longest Fibonacci
# subarray ending at the previous index:
# extend when nums[i] equals the sum of
# the two before it, otherwise reset to
# 2, the always-valid pair. The output
# is byte-identical to the Kara arms.


def longest_fibonacci_subarray(nums):
    if len(nums) < 2:
        return len(nums)
    cur = 2
    best = 2
    for i in range(2, len(nums)):
        if nums[i] == nums[i - 1] + nums[i - 2]:
            cur += 1
        else:
            cur = 2
        if cur > best:
            best = cur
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


def gen_case(length, rng):
    nums = []
    for i in range(length):
        draw = rng.next()
        if (i >= 2 and draw % 3 == 0
                and nums[i - 1] + nums[i - 2]
                <= 1000000000):
            nums.append(nums[i - 1]
                        + nums[i - 2])
        else:
            nums.append(1 + (draw // 3) % 6)
    return nums


def main():
    cases = [
        [1, 1, 1, 1, 2, 3, 5, 1],
        [5, 2, 7, 9, 16],
        [1000000000, 1000000000,
         1000000000],
        [],
        [7],
        [7, 9],
        [1, 2, 3],
        [1, 2, 4],
        [1, 1, 2, 3, 5, 8, 13],
        [2, 2, 4, 6, 10, 16],
        [0, 0, 0, 0],
        [0, 1, 1, 2, 3, 5],
        [3, 1, 4, 5, 9, 14, 1, 1, 2],
        [1, 2, 3, 5, 9],
        [10, 1, 11, 12, 23, 35],
        [1000000000, 1000000000,
         2000000000],
        [-1, 1, 0, 1, 1, 2],
        [5, 5, 10, 15, 25, 40, 65],
        [1, 3, 4, 7, 11, 18, 29, 47],
        [8, 13, 21, 34, 55, 89, 144, 233],
        [1, 2, 4, 8, 16, 32],
        [2, 3, 5, 8, 12],
        [1, 1, 2, 3, 5, 8, 12, 20, 32],
        [4, 7, 11, 18, 29],
    ]
    print(" ".join(
        str(longest_fibonacci_subarray(nums))
        for nums in cases))
    rng = Lcg(3708)
    big = 0
    for _ in range(200):
        nums = gen_case(48, rng)
        big = fold(
            big, longest_fibonacci_subarray(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3708)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 16
        nums = gen_case(length, rng)
        check = fold(
            check,
            longest_fibonacci_subarray(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
