# LeetCode #3701: Compute Alternating Sum --
# the star arm mirrored in Python. Given nums,
# return nums[0] - nums[1] + nums[2] - nums[3]
# + ... . The star arm signs each value by its
# index's parity in one enumerate/map/sum
# chain; the empty array answers 0. The output
# is byte-identical to the Kara arms.
#


def alternating_sum(nums):
    return sum(x if i % 2 == 0 else -x
               for i, x in enumerate(nums))


def fold(check, val):
    return (check * 131 + val) % 1000000007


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
        [1, 3, 5, 7],
        [100],
        [1],
        [1, 1],
        [2, 1],
        [1, 2],
        [5, 5, 5],
        [10, 1, 10, 1, 10],
        [100, 100, 100, 100],
        [1, 100],
        [100, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [7, 7, 7, 7, 7, 7],
        [],
        [42, 42, 42],
        [1, 1, 1, 1, 1],
        [99, 1, 99, 1, 99, 1],
    ]
    print(" ".join(
        str(alternating_sum(nums))
        for nums in cases))
    rng = Lcg(3701)
    big = 0
    for _ in range(200):
        nums = gen_case(rng, 100, 100)
        big = fold(big,
                   alternating_sum(nums) + 10000)
    print(f"big case: checksum {big}")
    rng = Lcg(3701)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 12
        nums = gen_case(rng, n, 20)
        check = fold(check,
                     alternating_sum(nums) + 10000)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
