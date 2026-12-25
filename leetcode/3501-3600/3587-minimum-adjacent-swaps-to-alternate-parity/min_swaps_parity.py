#!/usr/bin/env python3
# LeetCode #3587: Minimum Adjacent Swaps to
# Alternate Parity -- Python mirror of the star
# arm: one pass accumulating sum |pos - target|
# for the evens under both alternating patterns
# (targets 2k even-first, 2k + 1 odd-first for
# the k-th even), keeping the cheaper feasible
# pattern and answering -1 when the even count
# matches neither pattern's even slots. The
# output is byte-identical to the Kara arms.


def min_swaps_parity(nums):
    n = len(nums)
    k = 0
    sum_even_first = 0
    sum_odd_first = 0
    for i, x in enumerate(nums):
        if x % 2 == 0:
            sum_even_first += abs(i - 2 * k)
            sum_odd_first += abs(i - (2 * k + 1))
            k += 1
    ans = -1
    if k == (n + 1) // 2:
        ans = sum_even_first
    if k == n // 2:
        if ans == -1 or sum_odd_first < ans:
            ans = sum_odd_first
    return ans


def fold_check(check, got):
    return (check * 131 + (got + 1) % 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 10
    nums = []
    while len(nums) < n:
        v = 1 + rng.next() % 20
        if v not in nums:
            nums.append(v)
    return nums


def main():
    cases = [
        [2, 4, 6, 5, 7],
        [2, 4, 5, 7],
        [1, 2, 3],
        [4, 5, 6, 8],
        [1],
        [2],
        [1, 3],
        [2, 4],
        [2, 1],
        [1, 2],
        [2, 4, 5],
        [5, 7, 2],
        [2, 4, 6, 7, 9],
        [1, 3, 5, 2, 4],
        [1000000000, 999999999],
        [999999999, 1000000000],
        [1000000000, 999999998, 999999999],
        [1, 3, 5, 7],
        [2, 4, 6, 8],
        [3, 1, 4, 2],
        [6, 5, 4, 3, 2, 1],
        [1, 2, 3, 4, 5, 6],
        [2, 4, 1, 3],
    ]
    shown = [min_swaps_parity(nums) for nums in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for mask in range(1024):
        nums = [2 * i + 1 if (mask >> i) & 1 else 2 * i + 2
                for i in range(10)]
        big = fold_check(big, min_swaps_parity(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3587)
    check = 0
    for _ in range(1000):
        check = fold_check(
            check, min_swaps_parity(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
