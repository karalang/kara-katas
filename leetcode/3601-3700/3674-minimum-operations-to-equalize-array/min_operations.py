# LeetCode #3674: Minimum Operations to
# Equalize Array -- the star arm mirrored in
# Python. One operation on the whole array
# always equalizes it, so the answer is 0
# exactly when the array starts out equal,
# which the extremes decide: the smallest and
# largest elements coincide exactly when every
# element is the same. The output is
# byte-identical to the Kara arms.
#


MOD = 1000000007


def min_operations(nums):
    if not nums:
        return 0
    return 0 if min(nums) == max(nums) else 1


def fold(check, ans):
    return (check * 131 + ans) % MOD


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 12
    if t % 5 == 0:
        return [1 + t % 1000] * n
    return [1 + (37 * t + 53 * i + 17 * t * i)
            % 100000 for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [1 + rng.next() % 3 for _ in range(n)]


def main():
    cases = [
        [1, 2],
        [5, 5, 5],
        [],
        [1],
        [100000],
        [7, 7],
        [1, 1, 2],
        [2, 1, 1],
        [6, 10, 15],
        [12, 10],
        [8, 8, 8, 8],
        [100000, 99999],
        [1, 100000],
        [3, 3, 3, 4],
        [4, 3, 3, 3],
        [2, 4, 8, 16],
        [99999, 99999],
        [9, 9, 9, 9, 9],
    ]
    print(" ".join(str(min_operations(nums))
                   for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big, min_operations(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3674)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     min_operations(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
