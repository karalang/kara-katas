#!/usr/bin/env python3
# LeetCode #3494 bench -- Python: the star arm
# (prefix skills and the gap between consecutive
# potions, the gap being the maximum over wizards
# i of mana[j] * pref[i + 1] - mana[j + 1] *
# pref[i], plus the last potion's run) on 20
# random instances of n = 400 wizards and m = 400
# potions, skill then mana values in 1..=5000
# from the LCG (seed 3494). Each case runs the
# full 399 x 400 gap scan at constraint-scale
# values, so the scan dominates the 800 draws of
# generation, which is inside the timed region.
# The checksum folds in each answer.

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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3494
    check = 0
    for _case in range(20):
        skill = []
        for _i in range(400):
            seed, r = next_random(seed)
            skill.append(1 + r % 5000)
        mana = []
        for _j in range(400):
            seed, r = next_random(seed)
            mana.append(1 + r % 5000)
        check = (check * 131 + minimum_time(skill, mana)) % 1000000007
    print(f"20 random cases: checksum {check}")


if __name__ == "__main__":
    main()
