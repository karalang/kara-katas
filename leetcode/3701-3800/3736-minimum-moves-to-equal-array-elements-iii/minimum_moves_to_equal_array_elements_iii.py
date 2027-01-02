# LeetCode #3736: Minimum Moves to Equal
# Array Elements III -- the star arm
# mirrored in Python. Only increases are
# allowed, so every element must reach the
# current maximum and the answer is
# max(nums) * len(nums) - sum(nums); the
# empty array answers 0. The output is
# byte-identical to the Kara arms.


def min_moves(nums):
    if not nums:
        return 0
    return max(nums) * len(nums) - sum(nums)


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


def gen_case(rng, n, hi):
    return [1 + rng.next() % hi
            for _ in range(n)]


def main():
    cases = [
        [2, 1, 3],
        [4, 4, 5],
        [1],
        [100],
        [5, 5, 5],
        [1, 100],
        [100, 1],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [1, 1, 100],
        [100, 100, 1],
        [1, 1, 1, 1],
        [99, 100],
        [1, 99, 100],
        [10, 20, 30],
        [],
        [3, 3, 1, 3],
        [1, 3, 2],
        [100, 1, 100],
        [2, 2, 2, 1],
    ]
    print(" ".join(
        str(min_moves(nums)) for nums in cases))
    rng = Lcg(3736)
    big = 0
    for _ in range(200):
        nums = gen_case(rng, 100, 100)
        big = fold(big, min_moves(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3736)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 12
        nums = gen_case(rng, n, 20)
        check = fold(check, min_moves(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
