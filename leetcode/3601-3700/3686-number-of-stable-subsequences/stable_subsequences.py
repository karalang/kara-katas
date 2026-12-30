# LeetCode #3686: Number of Stable
# Subsequences -- the star arm mirrored in
# Python. Count the nonempty subsequences of
# nums with no three consecutive elements of
# the same parity, modulo 1000000007, by the
# four-state DP over last parity and trailing
# run length. The output is byte-identical to
# the Kara arms.
#

MOD = 1000000007


def stable_subsequences(nums):
    odd1 = odd2 = even1 = even2 = 0
    for x in nums:
        if x % 2 == 1:
            add1 = (1 + even1 + even2) % MOD
            add2 = odd1
            odd1 = (odd1 + add1) % MOD
            odd2 = (odd2 + add2) % MOD
        else:
            add1 = (1 + odd1 + odd2) % MOD
            add2 = even1
            even1 = (even1 + add1) % MOD
            even2 = (even2 + add2) % MOD
    return (odd1 + odd2 + even1 + even2) % MOD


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
    n = 1 + t % 16
    return [1 + (37 * t + 53 * i) % 99
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 12
    return [1 + rng.next() % 10
            for _ in range(n)]


def main():
    cases = [
        [1, 3, 5],
        [2, 3, 4, 2],
        [],
        [1],
        [2],
        [1, 3],
        [1, 3, 5, 7],
        [2, 4, 6, 8],
        [1, 2, 3, 4],
        [1, 2, 1, 2, 1],
        [100000, 99999],
        [100000, 100000, 100000],
        [1, 1, 2, 2, 1, 1],
        [2, 2, 2, 1],
        [1, 2, 2, 2, 1],
        [5, 5, 5, 5, 5],
        [1, 2, 3],
        [2, 1, 2, 1, 2],
        [3, 6, 9, 12, 15, 18],
    ]
    print(" | ".join(
        str(stable_subsequences(nums))
        for nums in cases))
    big = 0
    for t in range(200):
        big = fold(big, stable_subsequences(
            big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3686)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     stable_subsequences(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
