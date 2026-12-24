#!/usr/bin/env python3
# LeetCode #3487: Maximum Unique Subarray Sum After
# Deletion -- Python mirror of the star arm: one pass
# with a set of the positive values already counted,
# tracking the largest element for the no-positive
# case, where the non-empty remainder forces that
# element alone as the answer.


def max_sum(nums):
    seen = set()
    total = 0
    best = nums[0]
    for x in nums:
        if x > best:
            best = x
        if x > 0 and x not in seen:
            seen.add(x)
            total += x
    if best <= 0:
        return best
    return total


def fold_check(check, got):
    # got + 100: answers can be as low as -100, and
    # Kara's % is truncated where Python's % is floored,
    # so the shift by the constraint floor keeps every
    # mirror's checksum identical.
    return (check * 131 + got + 100) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = []
    shown.append(max_sum([1, 2, 3, 4, 5]))
    shown.append(max_sum([1, 1, 0, 1, 1]))
    shown.append(max_sum([1, 2, -1, -2, 1, 0, -1]))
    shown.append(max_sum([5]))
    shown.append(max_sum([-5]))
    shown.append(max_sum([0]))
    shown.append(max_sum([0, 0]))
    shown.append(max_sum([-3, -1, -7]))
    shown.append(max_sum([5, 5, 5]))
    shown.append(max_sum([100, -100, 100]))
    shown.append(max_sum([-100]))
    shown.append(max_sum([100, 99, 98]))
    shown.append(max_sum([2, -1, 2, -1, 3]))
    shown.append(max_sum([0, -1]))
    shown.append(max_sum([-1, 0, -2]))
    shown.append(max_sum([7, 7, 7, 7]))
    shown.append(max_sum([-2, -2]))
    shown.append(max_sum([1, -100, 2, -100, 3]))
    shown.append(max_sum([10, 20, 10, 20, 30]))
    shown.append(max_sum([-100, -99]))
    print(" ".join(str(x) for x in shown))
    # the big line: 20 instances of n = 1000 values in
    # -100..100 from the LCG (seed 1234567), sized so
    # the brute arm's first-occurrence scan still
    # finishes while the star and solution arms are
    # near-linear at and beyond the constraint maximum
    # (n = 100). The checksum folds in each answer.
    seed = 1234567
    check = 0
    for _case in range(20):
        nums = []
        for _i in range(1000):
            seed, r = next_random(seed)
            nums.append(r % 201 - 100)
        check = fold_check(check, max_sum(nums))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed 3487), within
    # the constraints: n in 1..12, then each value in
    # -3..5 -- a narrow range so duplicates, zeros and
    # all-nonpositive arrays are all common. The
    # checksum folds in each answer.
    seed = 3487
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(r % 9 - 3)
        check = fold_check(check, max_sum(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
