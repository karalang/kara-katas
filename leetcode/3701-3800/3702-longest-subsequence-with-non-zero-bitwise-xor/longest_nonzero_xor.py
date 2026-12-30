# LeetCode #3702: Longest Subsequence With
# Non-Zero Bitwise XOR -- the star arm
# mirrored in Python. Given nums, return
# the length of the longest subsequence
# whose bitwise XOR is non-zero, or 0 if
# there is none. If the whole array XORs
# to a non-zero value the answer is n; if
# it XORs to 0 but a non-zero element
# exists, dropping that element leaves a
# subsequence XORing to the dropped value,
# so the answer is n - 1; if every element
# is 0 the answer is 0. The output is
# byte-identical to the Kara arms.


def longest_subsequence(nums):
    total = 0
    any_nonzero = False
    for x in nums:
        total ^= x
        if x != 0:
            any_nonzero = True
    if total != 0:
        return len(nums)
    if any_nonzero:
        return len(nums) - 1
    return 0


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
    return [rng.next() % 16 for _ in range(16)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [rng.next() % 16 for _ in range(n)]


def main():
    cases = [
        [1, 2, 3],
        [2, 3, 4],
        [],
        [0],
        [1],
        [0, 0],
        [0, 5],
        [5, 5],
        [5, 0, 5],
        [1, 1, 1],
        [1, 2, 3, 4],
        [7, 7, 7, 7],
        [1000000000],
        [1000000000, 1000000000],
        [0, 0, 9, 0],
        [8, 9, 10],
        [3, 3, 3],
        [2, 2, 2, 2, 2],
        [0, 1],
        [10, 20, 30, 40],
    ]
    print(" ".join(
        str(longest_subsequence(nums))
        for nums in cases))
    rng = Lcg(3702)
    big = 0
    for _ in range(200):
        big = fold(big,
                   longest_subsequence(
                       big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3702)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     longest_subsequence(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
