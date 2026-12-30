# LeetCode #3689: Maximum Total Subarray
# Value I -- the star arm mirrored in
# Python. Choose exactly k non-empty
# subarrays, overlaps and repeats allowed,
# a subarray's value being its maximum
# minus its minimum; return the largest
# possible total, k * (max - min). The
# output is byte-identical to the Kara
# arms.
#


def max_total_value_i(nums, k):
    return k * (max(nums, default=0)
                - min(nums, default=0))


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
    n = 1 + t % 200
    return [(2654435761 * (200 * t + i + 1))
            % 1000000001 for i in range(n)]


def big_k(t):
    return 1 + (7919 * t) % 100000


def random_case(rng):
    n = 1 + rng.next() % 20
    return [rng.next() % 21 for _ in range(n)]


def main():
    cases = [
        [1, 3, 2],
        [4, 2, 5, 1],
        [],
        [7],
        [0],
        [0, 1000000000],
        [5, 5, 5],
        [3, 1],
        [1, 3],
        [10, 0, 10, 0],
        [2, 9, 4, 9, 2],
        [1000000000, 0],
        [6, 6, 1, 6],
        [0, 0, 1],
        [8, 3, 8, 3, 5],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [42, 42],
    ]
    ks = [2, 3, 5, 100000, 1, 100000, 10, 1,
          1, 4, 7, 2, 3, 100000, 6, 5, 5,
          99999]
    print(" | ".join(
        str(max_total_value_i(nums, k))
        for nums, k in zip(cases, ks)))
    big = 0
    for t in range(200):
        big = fold(big, max_total_value_i(
            big_case(t), big_k(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3689)
    check = 0
    for _ in range(1000):
        nums = random_case(rng)
        k = 1 + rng.next() % 10
        check = fold(check,
                     max_total_value_i(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
