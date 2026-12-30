# LeetCode #3712: Sum of Elements With
# Frequency Divisible by K -- the star arm
# mirrored in Python. Count with a dict,
# then sum value * freq over frequencies
# divisible by k. The output is
# byte-identical to the Kara arms.


def sum_divisible_by_k(nums, k):
    if k <= 0:
        return 0
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    ans = 0
    for value, freq in counts.items():
        if freq % k == 0:
            ans += value * freq
    return ans


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_nums(n, span, rng):
    return [1 + rng.next() % span
            for _ in range(n)]


def main():
    cases = [
        [1, 2, 2, 3, 3, 3, 3, 4],
        [1, 2, 3, 4, 5],
        [4, 4, 4, 1, 2, 3],
        [5],
        [5],
        [],
        [7, 7, 7, 7],
        [7, 7, 7, 7],
        [7, 7, 7, 7],
        [1, 1, 2, 2, 3, 3],
        [100, 100],
        [3, 3, 3, 2, 2, 1],
        [9, 9, 8, 8, 8, 8],
        [6, 6, 6, 6, 6, 6],
    ]
    ks = [2, 2, 3, 1, 2, 3, 2, 4, 3, 1, 2, 3,
          2, 3]
    print(" ".join(
        str(sum_divisible_by_k(c, k))
        for c, k in zip(cases, ks)))
    rng = Lcg(3712)
    big = 0
    for _ in range(200):
        nums = gen_nums(100, 100, rng)
        k = 1 + rng.next() % 10
        big = fold(big, sum_divisible_by_k(nums, k))
    print(f"big case: checksum {big}")
    rng = Lcg(3712)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 30
        nums = gen_nums(n, 10, rng)
        k = 1 + rng.next() % 5
        check = fold(check,
                     sum_divisible_by_k(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
