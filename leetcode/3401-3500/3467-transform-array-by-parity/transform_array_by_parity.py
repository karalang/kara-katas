#!/usr/bin/env python3
# LeetCode #3467: Transform Array by Parity --
# Python mirror of the star arm: count the evens, then
# that many 0s followed by 1s for the odds. No
# replacement pass and no sort.


def transform_array(nums):
    evens = sum(1 for x in nums if x % 2 == 0)
    return [0] * evens + [1] * (len(nums) - evens)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def show(nums):
    return " ".join(str(x) for x in nums)


# A random case within the constraints: n in 1..100,
# values in 1..1000.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 100
    nums = []
    for _ in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 1000)
    return seed, nums


def main():
    shown = [
        transform_array([4, 3, 2, 1]),
        transform_array([1, 5, 1, 4, 2]),
        transform_array([2]),
        transform_array([1]),
        transform_array([2, 4, 6, 8]),
        transform_array([1, 3, 5, 7]),
        transform_array([1000, 999]),
        transform_array([999, 1000]),
        transform_array([10, 9, 8, 7, 6, 5]),
        transform_array([1, 1, 1, 2]),
        transform_array([2, 2, 2, 1]),
        transform_array([100, 200, 300, 401, 501]),
        transform_array([7, 7, 8, 8, 9, 10]),
        transform_array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        transform_array([1000]),
        transform_array([999]),
    ]
    print(" | ".join(show(result) for result in shown))
    # the big line: n = 100 (the constraint maximum),
    # nums[i] = ((i * 2654435761) % 1000) + 1.
    nums = [(i * 2654435761) % 1000 + 1 for i in range(100)]
    print(f"big case: {show(transform_array(nums))}")
    # 2000 random cases from the LCG, as random_case above;
    # the checksum folds in each output element.
    seed = 3467
    check = 0
    for _ in range(2000):
        seed, nums = random_case(seed)
        for v in transform_array(nums):
            check = fold_check(check, v)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
