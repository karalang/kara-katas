#!/usr/bin/env python3
# LeetCode #3489 bench -- Python: the star arm (one
# subset-sum bitset per index as 64-bit words,
# bits |= bits << val per covering query, first
# prefix whose target bits are all set) on 200
# random instances of n = 10 values in 900..=1000
# with q = 1000 queries (l in 0..2, r in 7..9,
# val in 1..=10; wide ranges so edge indices are
# covered often enough to reach values near 1000)
# from the LCG (seed 3489). Generation is inside the timed
# region. The checksum folds in each answer (plus
# one, for -1).


def all_reached(nums, bits):
    for i, target in enumerate(nums):
        if (bits[i][target // 64] >> (target % 64)) & 1 == 0:
            return False
    return True


def min_zero_array(nums, queries):
    bits = []
    words = []
    for target in nums:
        w = (target + 64) // 64
        row = [0] * w
        row[0] = 1
        bits.append(row)
        words.append(w)
    if all_reached(nums, bits):
        return 0
    mask64 = (1 << 64) - 1
    for qi, (l, r, val) in enumerate(queries):
        for i in range(l, r + 1):
            for w in range(words[i] - 1, -1, -1):
                shifted = (bits[i][w] << val) & mask64
                if w > 0:
                    shifted |= bits[i][w - 1] >> (64 - val)
                bits[i][w] |= shifted
            excess = words[i] * 64 - (nums[i] + 1)
            if excess > 0:
                bits[i][words[i] - 1] &= (1 << (64 - excess)) - 1
        if all_reached(nums, bits):
            return qi + 1
    return -1


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3489
    check = 0
    for _case in range(200):
        nums = []
        for _i in range(10):
            seed, r = next_random(seed)
            nums.append(900 + r % 101)
        queries = []
        for _i in range(1000):
            seed, r = next_random(seed)
            l = r % 3
            seed, r = next_random(seed)
            rr = 7 + r % 3
            seed, r = next_random(seed)
            queries.append([l, rr, 1 + r % 10])
        check = (check * 131 + min_zero_array(nums, queries) + 1) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
