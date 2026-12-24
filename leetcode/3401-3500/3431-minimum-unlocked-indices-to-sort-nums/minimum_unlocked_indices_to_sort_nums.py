#!/usr/bin/env python3
# LeetCode #3431: Minimum Unlocked Indices to Sort
# Nums -- Python mirror of the star arm: the two
# gate intervals [first2, last1) and [first3, last2),
# with -1 when a 3 sits before a 1. The endpoints
# are found with next(...) over enumerate (and its
# reverse), the Python spelling of the Kara arm's
# position / rposition with unwrap_or sentinels.


def min_unlocked_indices(nums, locked):
    n = len(nums)
    first2 = next((i for i, x in enumerate(nums) if x == 2), n)
    last1 = next((i for i in range(n - 1, -1, -1) if nums[i] == 1), -1)
    first3 = next((i for i, x in enumerate(nums) if x == 3), n)
    last2 = next((i for i in range(n - 1, -1, -1) if nums[i] == 2), -1)
    if first3 < last1:
        return -1
    return sum(
        1
        for i, s in enumerate(locked)
        if s == 1 and ((first2 <= i < last1) or (first3 <= i < last2))
    )


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        min_unlocked_indices([1, 2, 1, 2, 3, 2], [1, 0, 1, 1, 0, 1]),
        min_unlocked_indices([1, 2, 1, 1, 3, 2, 2], [1, 0, 1, 1, 0, 1, 0]),
        min_unlocked_indices([1, 2, 1, 2, 3, 2, 1], [0, 0, 0, 0, 0, 0, 0]),
        min_unlocked_indices([], []),
        min_unlocked_indices([1], [1]),
        min_unlocked_indices([2, 1], [1, 0]),
        min_unlocked_indices([2, 1], [0, 1]),
        min_unlocked_indices([3, 2], [1, 1]),
        min_unlocked_indices([3, 1], [0, 0]),
        min_unlocked_indices([1, 1, 2, 2, 3, 3], [1, 1, 1, 1, 1, 1]),
        min_unlocked_indices([2, 2, 1, 1], [1, 1, 1, 1]),
        min_unlocked_indices([1, 3, 2], [1, 1, 1]),
        min_unlocked_indices([2, 1, 2, 1], [1, 1, 1, 1]),
        min_unlocked_indices([1, 2, 2, 1], [1, 1, 1, 1]),
        min_unlocked_indices([3, 2, 2], [1, 1, 1]),
        min_unlocked_indices([2, 3, 2], [1, 1, 1]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 10000 values, sorted blocks with
    # one inverted pair at each boundary (gates 3999
    # and 7000 must be unlocked), ten locked indices.
    big_nums = []
    big_locked = []
    for i in range(10000):
        if i < 3999:
            big_nums.append(1)
        elif i == 3999:
            big_nums.append(2)
        elif i == 4000:
            big_nums.append(1)
        elif i < 7000:
            big_nums.append(2)
        elif i == 7000:
            big_nums.append(3)
        elif i == 7001:
            big_nums.append(2)
        else:
            big_nums.append(3)
        big_locked.append(
            1 if i in (0, 2000, 3999, 4000, 5000, 6000, 7000, 7001, 8000, 9999) else 0
        )
    print(f"big case: {min_unlocked_indices(big_nums, big_locked)}")
    # 2000 random cases: n in 1..10, values in 1..3,
    # locked bits in 0..1, drawn value-then-locked.
    seed = 3431
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 10
        nums = []
        locked = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 3)
            seed, r = next_random(seed)
            locked.append(r % 2)
        check = fold_check(check, min_unlocked_indices(nums, locked))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
