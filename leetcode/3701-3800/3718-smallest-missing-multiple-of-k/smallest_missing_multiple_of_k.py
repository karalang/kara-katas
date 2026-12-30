# LeetCode #3718: Smallest Missing
# Multiple of K -- the star arm mirrored
# in Python. Put every value in a set,
# then walk the multiples k, 2k, 3k, ...
# and return the first one missing. The
# output is byte-identical to the Kara
# arms.


def smallest_missing_multiple(nums, k):
    seen = set(nums)
    m = k
    while m in seen:
        m += k
    return m


def fold(check, val):
    return (check * 131 + val) % 1000000007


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
    cases = [([8, 2, 3, 4, 6], 2),
             ([1, 4, 7, 10, 15], 5),
             ([1], 1), ([2], 1),
             ([1, 2, 3], 1), ([100], 100),
             ([99], 100), ([5, 10, 15], 5),
             ([10, 15], 5),
             ([3, 6, 9, 12], 3),
             ([6, 9, 12], 3),
             ([2, 2, 4, 4], 2),
             ([1, 3, 5, 7], 2),
             ([2, 4, 7, 8], 2), ([], 7),
             ([7], 7), ([14, 7, 21, 28], 7),
             ([50, 100], 50),
             ([100, 50], 25),
             ([4, 8, 12, 16, 20], 4)]
    print(" ".join(
        str(smallest_missing_multiple(n, k))
        for n, k in cases))
    rng = Lcg(3718)
    big = 0
    for _ in range(200):
        nums = gen_nums(100, 100, rng)
        k = 1 + rng.next() % 100
        big = fold(big,
                   smallest_missing_multiple(
                       nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3718)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 20
        nums = gen_nums(length, 12, rng)
        k = 1 + rng.next() % 6
        check = fold(check,
                     smallest_missing_multiple(
                         nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
