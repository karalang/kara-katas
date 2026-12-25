#!/usr/bin/env python3
# LeetCode #3550: Smallest Index With
# Digit Sum Equal to Index -- Python
# mirror of the star arm: idiomatic
# iterator search. enumerate pairs each
# index with its value and the first
# pair whose value's digit sum equals
# its index gives the answer, or -1
# when there is no match. The digit
# sum is the plain arithmetic
# peel-the-last-digit loop (0 sums to
# 0). Output is byte-identical to the
# Kara arms.


def digit_sum(x):
    total = 0
    while x > 0:
        total += x % 10
        x //= 10
    return total


def smallest_index(nums):
    return next(
        (i for i, x in enumerate(nums)
         if digit_sum(x) == i), -1)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def value_with_digit_sum(t):
    if t <= 9:
        return t
    if t <= 18:
        return 9 + 10 * (t - 9)
    return 99 + 100 * (t - 18)


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 100
    nums = []
    for _ in range(n):
        seed, draw = next_random(seed)
        nums.append(draw % 1001)
    return seed, nums


def fold_check(check, got):
    return (check * 131 + got + 2) % 1000000007


def main():
    cases = [
        [1, 3, 2],
        [1, 10, 11],
        [1, 2, 3],
        [0],
        [1],
        [1000],
        [5, 10, 999],
        [9, 19, 29],
        [2, 2, 2],
        [0, 10, 20],
        [999, 999, 999],
        [10, 10],
        [100, 200, 2],
        [100, 200, 300],
        [5, 5, 5, 5, 5, 5],
        [1000, 0, 1000, 1000, 1000, 1000,
         1000, 1000, 1000, 18],
    ]
    shown = [smallest_index(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    big = 0
    for t in range(28):
        nums = [0 if i == 1 else 1000
                for i in range(100)]
        nums[t] = value_with_digit_sum(t)
        big = fold_check(big, smallest_index(nums))
    for v in [0, 1, 9, 10, 19, 99, 199, 999,
              1000, 123, 500]:
        for length in [5, 100]:
            big = fold_check(
                big, smallest_index([v] * length))
    for length in [1, 2, 28, 100]:
        nums = [0 if i == 1 else 1000
                for i in range(length)]
        big = fold_check(big, smallest_index(nums))
    print(f"big case: checksum {big}")
    seed = 3550
    check = 0
    for _case in range(1000):
        seed, nums = random_case(seed)
        check = fold_check(check,
                           smallest_index(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
