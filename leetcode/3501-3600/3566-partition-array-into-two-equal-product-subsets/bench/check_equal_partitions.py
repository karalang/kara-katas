#!/usr/bin/env python3
# LeetCode #3566 bench -- Python: the
# star arm (recursive depth-first
# assignment in array order, side A
# before side B, pruning an assignment
# whose side product would exceed
# target, both sides nonempty at the
# leaf) on 20000 cases of n = 12
# generated in the loop from the LCG
# (seed 3566): a mode uniform in 0..2 --
# constructive equal-product groups
# (triples [x * y, x, y] and quadruples
# [a, b * c, b, a * c] with distinct
# elements, shuffled), the same
# construction at target + 1, or
# distinct values uniform in 1..100 with
# a target uniform in 1..100000.
# Generation is inside the timed region
# for every implementation. The sink
# folds each boolean result as check =
# (check * 131 + (got as i64) + 1) %
# 1000000007.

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


def main():
    seed = 3566
    check = 0
    for _case in range(20000):
        seed, (nums, target) = make_case(
            seed, 12)
        got = check_equal_partitions(
            nums, target)
        check = (check * 131
                 + (1 if got else 0) + 1) \
            % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
