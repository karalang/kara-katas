# LeetCode #3738: Longest Non-Decreasing
# Subarray After Replacing at Most One
# Element -- the star arm mirrored in
# Python. Prefix and suffix
# non-decreasing runs; try every index
# as the replaced element, joining the
# two neighbouring runs when the
# neighbours are compatible and
# extending one side otherwise. The
# output is byte-identical to the Kara
# arms.


def longest_non_decreasing_after_replacement(nums):
    n = len(nums)
    if n == 0:
        return 0
    left = []
    for i in range(n):
        if i > 0 and nums[i - 1] <= nums[i]:
            left.append(left[i - 1] + 1)
        else:
            left.append(1)
    right = [1] * n
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]:
            right[i] = right[i + 1] + 1
    best = 1
    for i in range(n):
        l = left[i - 1] if i > 0 else 0
        r = right[i + 1] if i + 1 < n else 0
        if (i == 0 or i == n - 1
                or nums[i - 1] <= nums[i + 1]):
            cand = l + 1 + r
        else:
            cand = max(l, r) + 1
        if cand > best:
            best = cand
    return best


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


def gen_big(n, rng):
    return [rng.next() % 11 - 5
            for _ in range(n)]


def gen_small(n, rng):
    return [rng.next() % 9 - 4
            for _ in range(n)]


def main():
    cases = [[1, 2, 3, 1, 2], [2, 2, 2, 2, 2], [2, 3, 1, 2], [1, 3, 2, 2], [3, 2, 1], [5], [2, 1], [1, 2], [2, 2, 1, 2], [1, 1, 3, 2, 2, 4], [], [10, 1, 2, 3], [1, 2, 3, 0], [3, 1, 2], [2, 1, 2], [1, 3, 2], [4, 4, 4, 1, 4, 4], [-5, -1, -3, 0, 0, 7], [1, 2, 1, 2, 1, 2], [9, 8, 7, 6, 5]]
    print(" ".join(
        str(longest_non_decreasing_after_replacement(c)) for c in cases))
    rng = Lcg(3738)
    big = 0
    for _ in range(200):
        big = fold(big, longest_non_decreasing_after_replacement(
            gen_big(20, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3738)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 10
        check = fold(check, longest_non_decreasing_after_replacement(
            gen_small(n, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
