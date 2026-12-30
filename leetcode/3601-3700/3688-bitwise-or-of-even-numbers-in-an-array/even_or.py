# LeetCode #3688: Bitwise OR of Even Numbers
# in an Array -- the star arm mirrored in
# Python. Return the bitwise OR of all the
# even numbers in nums, or 0 when there are
# none. The output is byte-identical to the
# Kara arms.
#

from functools import reduce


def even_or(nums):
    return reduce(lambda acc, x: acc | x,
                  filter(lambda x: x % 2 == 0,
                         nums), 0)


def fold(check, x):
    return (check * 131 + x) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 100
    return [1 + (37 * t + 53 * i) % 100
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 20
    return [1 + rng.next() % 100
            for _ in range(n)]


def main():
    cases = [
        [1, 2, 3, 4, 5, 6],
        [7, 9, 11],
        [1, 8, 16],
        [],
        [2],
        [1],
        [0],
        [100],
        [99, 100],
        [2, 4, 8, 16, 32, 64],
        [64, 32],
        [6, 6, 6],
        [1, 3, 5, 7, 9],
        [10, 12],
        [90, 85],
        [96, 80],
        [50, 51, 52],
        [98, 99],
    ]
    print(" | ".join(str(even_or(nums))
                     for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big, even_or(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3688)
    check = 0
    for _ in range(1000):
        check = fold(
            check, even_or(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
