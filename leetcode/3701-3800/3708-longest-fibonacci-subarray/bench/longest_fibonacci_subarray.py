# Bench for LeetCode #3708: the star arm
# on 20000 cases generated in the loop.
# The LCG seeded 3708 -- state = (state
# * 1103515245 + 12345) % 2147483648,
# draw = state // 65536 -- continues
# across cases, and each case builds an
# array of length 500 planting Fibonacci
# extensions: at each position i >= 2,
# if draw % 3 == 0 and the sum of the
# previous two is at most 10^9, that sum
# is appended, otherwise a fresh value
# 1 + (draw // 3) % 6 in 1..6 is
# appended, so values stay within the
# constraints and answers run from 5 to
# 16. Each case runs the star arm: one
# scan keeping the current run length,
# extending on a matching triple and
# resetting to 2 otherwise; generation
# is inside the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans), where
# fold(check, v) = (check * 131 + v) %
# 1000000007, and prints "20000 cases:
# checksum N".


def longest_fibonacci_subarray(nums):
    if len(nums) < 2:
        return len(nums)
    cur = 2
    best = 2
    for i in range(2, len(nums)):
        if nums[i] == nums[i - 1] + nums[i - 2]:
            cur += 1
        else:
            cur = 2
        if cur > best:
            best = cur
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


def main():
    rng = Lcg(3708)
    check = 0
    for _ in range(20000):
        nums = []
        for i in range(500):
            draw = rng.next()
            if (i >= 2 and draw % 3 == 0
                    and nums[i - 1] + nums[i - 2]
                    <= 1000000000):
                nums.append(nums[i - 1]
                            + nums[i - 2])
            else:
                nums.append(1 + (draw // 3) % 6)
        check = fold(
            check,
            longest_fibonacci_subarray(nums))
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
