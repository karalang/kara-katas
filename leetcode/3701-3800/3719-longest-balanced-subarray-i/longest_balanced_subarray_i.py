# LeetCode #3719: Longest Balanced
# Subarray I -- the star arm mirrored
# in Python. Expand the right edge
# from each left edge, keeping one set
# of the values seen in the window and
# diff, the distinct-even count minus
# the distinct-odd count; the window
# is balanced exactly when diff == 0,
# and the scan stops once no later
# left edge can beat the best. The
# output is byte-identical to the Kara
# arms.


def longest_balanced(nums):
    n = len(nums)
    best = 0
    for left in range(n):
        if n - left <= best:
            break
        seen = set()
        diff = 0
        for right in range(left, n):
            x = nums[right]
            if x not in seen:
                seen.add(x)
                diff += 1 if x % 2 == 0 else -1
            if diff == 0:
                best = max(best, right - left + 1)
    return best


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
    cases = [[2, 5, 4, 3], [3, 2, 2, 5, 4],
             [1, 2, 3, 2], [2], [1],
             [2, 4, 6], [1, 3, 5],
             [2, 2, 2, 1], [1, 1, 1, 2],
             [2, 4, 1], [1, 3, 2],
             [2, 4, 6, 1, 3, 5],
             [1, 3, 5, 2, 4, 6],
             [2, 4, 1, 3, 6, 5], [],
             [100000, 99999],
             [2, 4, 6, 8, 1],
             [1, 3, 5, 7, 2],
             [2, 1, 4, 3, 6, 5, 8, 7],
             [4, 4, 4, 3, 3, 2],
             [2, 2, 4, 4, 1, 1, 3, 3],
             [2, 2, 4, 1], [1, 1, 3, 2],
             [8, 2, 9, 4, 7, 6, 5]]
    print(" ".join(str(longest_balanced(n))
                   for n in cases))
    rng = Lcg(3719)
    big = 0
    for _ in range(40):
        nums = gen_nums(100, 30, rng)
        big = fold(big, longest_balanced(nums))
    print(f"big case: checksum {big}")
    rng = Lcg(3719)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 30
        nums = gen_nums(length, 12, rng)
        check = fold(check,
                     longest_balanced(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
