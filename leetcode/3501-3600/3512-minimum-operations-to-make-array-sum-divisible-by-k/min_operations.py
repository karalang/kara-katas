#!/usr/bin/env python3
# LeetCode #3512: Minimum Operations to Make
# Array Sum Divisible by K -- Python mirror of
# the star arm: sum(nums) % k, the remainder
# being exactly the number of unit decrements
# that first reaches a multiple of k.


def min_operations(nums, k):
    return sum(nums) % k


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n):
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 1000)
    return seed, nums


def main():
    cases = [
        [3, 9, 7],
        [4, 1, 3],
        [3, 2],
        [],
        [1],
        [1],
        [1000],
        [1000],
        [1, 1, 1],
        [1, 1, 1],
        [10, 10, 10],
        [5],
        [5],
        [999, 1],
        [2, 3, 4],
        [100, 200, 300],
    ];
    ks = [
        5, 4, 6, 5, 1, 100, 100, 97,
        3, 2, 7, 5, 6, 100, 100, 7,
    ];
    shown = []
    for i in range(len(cases)):
        shown.append(min_operations(cases[i], ks[i]))
    print(" ".join(str(x) for x in shown))
    # the big case: an array of length 1000 (the
    # constraint maximum) with values in 1..=1000
    # from the LCG (seed 1234567), k = 97.
    seed, big = random_nums(1234567, 1000)
    print(f"big case: checksum {fold_check(0, min_operations(big, 97))}")
    # 1000 random cases from the LCG (seed 3512),
    # within the constraints: length in 1..=20
    # drawn first, then values in 1..=1000, then
    # k in 1..=100.
    seed = 3512
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        seed, nums = random_nums(seed, n)
        seed, r = next_random(seed)
        k = 1 + r % 100
        check = fold_check(check, min_operations(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
