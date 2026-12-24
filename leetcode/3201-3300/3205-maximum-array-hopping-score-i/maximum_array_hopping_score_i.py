#!/usr/bin/env python3
# LeetCode #3205: Maximum Array Hopping Score I --
# Python mirror of the star arm: suffix-maximum greedy. A hop
# from i to j earns (j - i) * nums[j], one copy of nums[j]
# per unit step spanned, so the step ending at position i is
# paid at best the suffix maximum max(nums[i..]) -- and
# hopping only onto suffix records achieves every one of
# those rates at once. One right-to-left pass accumulating
# the running maximum; nums[0] is never read.


def maximum_array_hopping_score_i(nums):
    best = 0
    total = 0
    for i in range(len(nums) - 1, 0, -1):
        if nums[i] > best:
            best = nums[i]
        total += best
    return total


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        maximum_array_hopping_score_i([1, 5, 8]),
        maximum_array_hopping_score_i([4, 5, 2, 8, 9, 1, 3]),
        maximum_array_hopping_score_i([2, 1]),
        maximum_array_hopping_score_i([1, 1, 1, 1]),
        maximum_array_hopping_score_i([5, 4, 3, 2, 1]),
        maximum_array_hopping_score_i([1, 2, 3, 4]),
        maximum_array_hopping_score_i([10, 1, 100]),
        maximum_array_hopping_score_i([3, 100000]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: one array of 4000 values (i % 1000) + 1 for
    # i in 1..4000.
    big = [i % 1000 + 1 for i in range(1, 4001)]
    print(f"big case: n={len(big)}, score {maximum_array_hopping_score_i(big)}")
    # 2000 random arrays: 2..21 values in 1..100000.
    seed = 3205
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 20
        nums = []
        for _v in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 100000)
        check = (check * 131 + maximum_array_hopping_score_i(nums)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
