# LeetCode #3678: Smallest Absent Positive
# Greater Than Average -- the star arm mirrored
# in Python. The search starts at max(1, sum //
# n + 1), where Python's // already floors for a
# negative sum (the Kara arm spells the same
# floor div_euclid), and steps up while the
# candidate is in the set of values. The output
# is byte-identical to the Kara arms.
#



MOD = 1000000007


def smallest_absent_positive(nums):
    seen = set(nums)
    candidate = max(1, sum(nums) // len(nums) + 1)
    while candidate in seen:
        candidate += 1
    return candidate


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
    n = 1 + t % 100
    return [-50 + (37 * i + 11 * t) % 151
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [-5 + rng.next() % 18
            for _ in range(n)]


def main():
    cases = [
        [3, 5],
        [-1, 1, 2],
        [4, -1],
        [1],
        [2],
        [0],
        [-100],
        [100],
        [1, 2],
        [1, 2, 3],
        [2, 3],
        [5, 5, 5],
        [1, 1, 1],
        [10, -10],
        [6, 1, 2, 3, 4, 5],
        [100, 100],
        [-100, 100],
        [1, 3],
        [1, 2, 4],
        [-3, 0],
    ]
    print(" ".join(
        str(smallest_absent_positive(nums))
        for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   smallest_absent_positive(
                       big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3678)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     smallest_absent_positive(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
