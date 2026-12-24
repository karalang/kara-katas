#!/usr/bin/env python3
# LeetCode #3507 bench -- Python: the star arm
# (while some adjacent pair is out of order,
# merge the leftmost minimum-sum adjacent pair
# found by min over the pair indices, and
# delete the right element) on 6000 random
# cases of 50 values in -1000..=1000 from the
# LCG (seed 3507). Generation is inside the
# timed region. The checksum folds in each
# answer.


def minimum_pair_removal(nums):
    a = list(nums)
    ops = 0
    while any(x > y for x, y in zip(a, a[1:])):
        i = min(range(len(a) - 1),
                key=lambda i: a[i] + a[i + 1])
        a[i] = a[i] + a[i + 1]
        del a[i + 1]
        ops += 1
    return ops


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3507
    check = 0
    for _case in range(6000):
        nums = []
        for _i in range(50):
            seed, r = next_random(seed)
            nums.append(-1000 + r % 2001)
        got = minimum_pair_removal(nums)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"6000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
