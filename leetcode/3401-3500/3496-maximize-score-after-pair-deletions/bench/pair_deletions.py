#!/usr/bin/env python3
# LeetCode #3496 bench -- Python: the star arm
# (reverse thinking: total minus the minimum
# adjacent-pair sum, pair sums materialized) on 50
# random instances of n = 100000, values in
# -10000..=10000, from the LCG (seed 3496). n is
# even, so an adjacent pair survives; the total is
# a random walk of standard deviation ~1.8M
# against a minimum pair near -19000, so answers
# are large and sign-varying and the sink
# discriminates. Generation is inside the timed
# region. The checksum folds in each answer,
# residues folded back into range because answers
# can be negative.


def max_score(nums):
    total = sum(nums)
    if len(nums) % 2 == 1:
        return total - min(nums)
    pairs = [nums[i] + nums[i + 1] for i in range(len(nums) - 1)]
    return total - min(pairs)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3496
    check = 0
    for _case in range(50):
        nums = []
        for _i in range(100000):
            seed, r = next_random(seed)
            nums.append(r * 20001 // 32768 - 10000)
        check = ((check * 131 + max_score(nums)) % 1000000007
                 + 1000000007) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
