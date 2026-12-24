#!/usr/bin/env python3
# LeetCode #3494: Find the Minimum Amount of
# Time to Brew Potions -- Python mirror of the
# star arm: prefix skills and the gap between
# consecutive potions, the gap being the maximum
# over wizards i of
# mana[j] * pref[i + 1] - mana[j + 1] * pref[i],
# plus the last potion's run pref[n] * mana[m - 1].

from itertools import accumulate


def minimum_time(skill, mana):
    n = len(skill)
    pref = [0] + list(accumulate(skill))
    gaps = sum(
        max(mana[j] * pref[i] - mana[j + 1] * pref[i - 1]
            for i in range(1, n + 1))
        for j in range(len(mana) - 1)
    )
    return gaps + pref[n] * mana[-1]


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_vec(seed, length, val_mod):
    v = []
    for _i in range(length):
        seed, r = next_random(seed)
        v.append(1 + r % val_mod)
    return seed, v


def main():
    shown = [
        minimum_time([1, 5, 2, 4], [5, 1, 4, 2]),
        minimum_time([1, 1, 1], [1, 1, 1]),
        minimum_time([1, 2, 3, 4], [1, 2]),
        minimum_time([1], [1]),
        minimum_time([5], [3]),
        minimum_time([5], [1, 2, 3]),
        minimum_time([1, 2, 3], [4]),
        minimum_time([2, 2], [3, 3]),
        minimum_time([1, 10], [10, 1]),
        minimum_time([10, 1], [1, 10]),
        minimum_time([3, 1, 2], [2, 2, 2]),
        minimum_time([1, 1, 1, 1], [4, 3, 2, 1]),
        minimum_time([1, 1, 1, 1], [1, 2, 3, 4]),
        minimum_time([2, 3], [5, 5, 5]),
        minimum_time([4, 1, 4], [1, 100]),
        minimum_time([4, 1, 4], [100, 1]),
        minimum_time([1, 100, 1], [1, 1]),
        minimum_time([5000], [5000]),
        minimum_time([5000, 5000], [5000, 5000]),
        minimum_time([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        minimum_time([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        minimum_time([2, 7, 1, 8], [3, 1, 4, 1, 5]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 150 wizards and m = 150
    # potions, skill then mana drawn from the LCG
    # (seed 1234567) with values in 1..=5 -- small
    # values, so the brute arm's one-step-at-a-time
    # search for each start time stays feasible,
    # while the pipeline still overlaps heavily.
    # The checksum folds in the answer.
    seed, skill = random_vec(1234567, 150, 5)
    seed, mana = random_vec(seed, 150, 5)
    print(f"big case: checksum {fold_check(0, minimum_time(skill, mana))}")
    # 1000 random cases from the LCG (seed 3494),
    # within the constraints: n in 1..=8 and m in
    # 1..=6 drawn first, then skill and mana values
    # in 1..=5 -- few values, so equal mana, rising
    # and falling mana, and single-wizard and
    # single-potion cases are all common.
    seed = 3494
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        m = 1 + r % 6
        seed, skill = random_vec(seed, n, 5)
        seed, mana = random_vec(seed, m, 5)
        check = fold_check(check, minimum_time(skill, mana))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
