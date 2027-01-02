# LeetCode #3727: Maximum Alternating
# Sum of Squares -- the star arm
# mirrored in Python. Sort the squares
# ascending, subtract the smallest
# floor(n / 2), add the largest
# ceil(n / 2). The output is
# byte-identical to the Kara arms.


def max_alternating_sum(nums):
    sq = sorted(x * x for x in nums)
    k = len(sq) // 2
    return sum(sq[k:]) - sum(sq[:k])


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


def gen_nums(length, rng):
    return [(rng.next() % 1601 - 800) * 50
            for _ in range(length)]


def main():
    cases = [[1, 2, 3], [1, -1, 2, -2, 3, -3], [1], [0], [-5], [0, 0], [1, 2], [2, 1], [-1, -2, -3], [3, -1, 2, 4], [5, 5, 5], [40000], [-40000, 40000], [40000, 0, -40000], [10, -20, 30, -40], [1, 1, 1, 1], [7], [0, 1], [2, 2, 3, 3, 3], [-40000, -39999]]
    print(" ".join(
        str(max_alternating_sum(nums))
        for nums in cases))
    rng = Lcg(3727)
    big = 0
    for _ in range(200):
        nums = gen_nums(100, rng)
        big = fold(big,
                   max_alternating_sum(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3727)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 30
        nums = gen_nums(length, rng)
        check = fold(check,
                     max_alternating_sum(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
