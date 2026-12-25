#!/usr/bin/env python3
# LeetCode #3566: Partition Array into
# Two Equal Product Subsets -- Python
# mirror of the star arm: recursive
# depth-first assignment in array order,
# side A tried before side B, pruning an
# assignment whose side product would
# exceed target (tested as prod <=
# target // x before multiplying), and
# requiring both products equal to
# target with both sides nonempty at the
# leaf. The search order is identical to
# the Kara star arm and the harness
# generation is the same LCG
# construction, so the output is byte-
# identical to the Kara arms.

def check_equal_partitions(nums, target):
    if len(nums) < 2 or target < 1:
        return False

    def assign(i, prod_a, prod_b,
               count_a, count_b):
        if i == len(nums):
            return (prod_a == target
                    and prod_b == target
                    and count_a > 0
                    and count_b > 0)
        x = nums[i]
        if prod_a <= target // x:
            if assign(i + 1, prod_a * x,
                      prod_b, count_a + 1,
                      count_b):
                return True
        if prod_b <= target // x:
            if assign(i + 1, prod_a,
                      prod_b * x, count_a,
                      count_b + 1):
                return True
        return False

    return assign(0, 1, 1, 0, 0)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def distinct_from(nums, elems):
    for i in range(len(elems)):
        if elems[i] > 100:
            return False
        for j in range(len(elems)):
            if i < j and elems[i] == elems[j]:
                return False
        if elems[i] in nums:
            return False
    return True


def constructed_case(seed, n):
    nums = []
    target = 1
    rem = n
    while rem > 0:
        if rem == 5:
            nums.append(1)
            rem -= 1
            continue
        if rem == 3 or rem == 6:
            size = 3
        elif rem == 4:
            size = 4
        else:
            seed, draw = next_random(seed)
            size = 3 if draw % 2 == 0 else 4
        while True:
            if size == 3:
                seed, draw = next_random(seed)
                x = 2 + draw % 11
                seed, draw = next_random(seed)
                y = 2 + draw % 11
                elems = [x * y, x, y]
                factor = x * y
            else:
                seed, draw = next_random(seed)
                a = 2 + draw % 11
                seed, draw = next_random(seed)
                b = 2 + draw % 11
                seed, draw = next_random(seed)
                c = 2 + draw % 5
                elems = [a, b * c, b, a * c]
                factor = a * b * c
            if distinct_from(nums, elems):
                break
        nums += elems
        target *= factor
        rem -= size
    i = len(nums) - 1
    while i > 0:
        seed, draw = next_random(seed)
        j = draw % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
        i -= 1
    return seed, (nums, target)


def make_case(seed, n):
    seed, draw = next_random(seed)
    mode = draw % 3
    if mode == 2:
        nums = []
        while len(nums) < n:
            seed, draw = next_random(seed)
            v = 1 + draw % 100
            if v not in nums:
                nums.append(v)
        seed, draw = next_random(seed)
        return seed, (nums, 1 + draw % 100000)
    seed, (nums, target) = constructed_case(
        seed, n)
    if mode == 1:
        target += 1
    return seed, (nums, target)


def random_case(seed):
    seed, draw = next_random(seed)
    n = 3 + draw % 10
    return make_case(seed, n)


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)
            + 1) % 1000000007


def main():
    cases = [
        ([3, 1, 6, 8, 4], 24),
        ([2, 5, 3, 7], 15),
        ([1, 2, 3, 6], 6),
        ([2, 3, 7, 42], 42),
        ([2, 3, 7, 41], 42),
        ([8, 9, 6, 12], 72),
        ([8, 9, 6, 13], 72),
        ([2, 4, 8, 16], 32),
        ([3, 9, 27, 81], 243),
        ([100, 99, 98, 97], 9900),
        ([1, 100, 2, 50], 100),
        ([1, 2, 4, 8, 16, 32], 256),
        ([7, 11, 13, 17], 77),
        ([6, 35, 10, 21], 210),
        ([6, 35, 10, 22], 210),
        ([1, 3, 5, 15], 15),
        ([2, 6, 3, 4], 12),
        ([1, 2, 3], 1),
        ([2, 3, 6], 6),
        ([2, 3, 7], 6),
    ]
    shown = ["true" if check_equal_partitions(
        nums, target) else "false"
        for (nums, target) in cases]
    print(" ".join(shown))
    big = 0
    for a in range(2, 31):
        for b in range(a + 1, 31):
            c = a * b
            if c <= 100:
                nums = [a, b, c]
                big = fold_check(big,
                    check_equal_partitions(
                        nums, c))
                big = fold_check(big,
                    check_equal_partitions(
                        nums, c + 1))
                big = fold_check(big,
                    check_equal_partitions(
                        [a, b, c, 1], c))
    for a in range(2, 13):
        for b in range(2, 13):
            for c in range(2, 7):
                nums = [a, b * c, b, a * c]
                if distinct_from([], nums):
                    big = fold_check(big,
                        check_equal_partitions(
                            nums, a * b * c))
                    big = fold_check(big,
                        check_equal_partitions(
                            nums, a * b * c + 1))
    max_cases = [
        ([49, 100, 50, 98, 47, 96, 48, 94,
          45, 92, 46, 90], 91530432000),
        ([49, 100, 50, 98, 47, 96, 48, 94,
          45, 92, 46, 90], 91530432001),
        ([89, 90, 91, 92, 93, 94, 95, 96,
          97, 98, 99, 100],
         1000000000000000),
        ([89, 90, 91, 92, 93, 94, 95, 96,
          97, 98, 99, 100],
         999999999999999),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
          11, 12], 1),
    ]
    for (nums, target) in max_cases:
        big = fold_check(big,
            check_equal_partitions(
                nums, target))
    print(f"big case: checksum {big}")
    seed = 3566
    check = 0
    for _case in range(1000):
        seed, (nums, target) = random_case(seed)
        check = fold_check(check,
            check_equal_partitions(nums, target))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
