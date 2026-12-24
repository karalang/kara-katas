#!/usr/bin/env python3
# LeetCode #3496: Maximize Score After Pair
# Deletions -- Python mirror of the star arm:
# reverse thinking, total minus the minimum
# surviving block (one element for odd n, one
# adjacent pair for even n), pair sums
# materialized and reduced with min.


def max_score(nums):
    total = sum(nums)
    if len(nums) % 2 == 1:
        return total - min(nums)
    pairs = [nums[i] + nums[i + 1] for i in range(len(nums) - 1)]
    return total - min(pairs)


def fold_check(check, got):
    # answers can be negative, so fold the residue
    # back into 0..1000000007
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_nums(seed, n, bound):
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(r % (2 * bound + 1) - bound)
    return seed, nums


def main():
    shown = [
        max_score([2, 4, 1]),
        max_score([5, -1, 4, 2]),
        max_score([7]),
        max_score([-5]),
        max_score([7, 8]),
        max_score([-3, -4]),
        max_score([1, 2, 3]),
        max_score([3, 2, 1]),
        max_score([-1, -2, -3]),
        max_score([10, -100, 10]),
        max_score([4, 1, 3, 2, 6]),
        max_score([5, 2, 8, 1, 7, 3]),
        max_score([0, 0, 0]),
        max_score([0, 0, 0, 0]),
        max_score([-5, -1, -4, -2]),
        max_score([10000, 10000, 10000]),
        max_score([-10000, -10000, -10000, -10000]),
        max_score([2, -1, 2, -1, 2]),
        max_score([8, 3, 5, 1]),
        max_score([1, 100, 2, 100, 3]),
        max_score([6, 6, 6, 6, 6, 6]),
        max_score([-2, 5, -2, 5, -2]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 500 (even, so an adjacent
    # pair survives), values in -10000..=10000 from
    # the LCG (seed 1234567). 500 is as large as the
    # brute arm's O(n^2) interval table comfortably
    # allows in the harness; the star and Solution
    # arms are linear and handle the constraint
    # maximum in the bench. The checksum folds in
    # the answer.
    seed = 1234567
    nums = []
    for _i in range(500):
        # scale the 0..32767 draw onto
        # -10000..=10000; a bare % 20001 would
        # double-weight the low residues and skew
        # every value negative
        seed, r = next_random(seed)
        nums.append(r * 20001 // 32768 - 10000)
    print(f"big case: checksum {fold_check(0, max_score(nums))}")
    # 1000 random cases from the LCG (seed 3496),
    # within the constraints: n in 1..=12 drawn
    # first, then values in -10..=10 -- both
    # parities, singletons, pairs, all-negative
    # arrays and negative answers are all common.
    seed = 3496
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, nums = random_nums(seed, n, 10)
        check = fold_check(check, max_score(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
