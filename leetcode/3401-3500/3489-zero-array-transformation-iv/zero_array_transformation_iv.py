#!/usr/bin/env python3
# LeetCode #3489: Zero Array Transformation IV --
# Python mirror of the star arm: one subset-sum
# bitset per index as a list of 64-bit words,
# updated query by query (bits |= bits << val,
# high word first, top word masked), returning the
# first prefix length at which every target bit is
# set, or -1.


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


def fold_check(check, got):
    # got + 1 keeps the fold non-negative when got is -1.
    return (check * 131 + got + 1) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed, n, num_mod, q, max_val):
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(r % num_mod)
    queries = []
    for _i in range(q):
        seed, r = next_random(seed)
        l = r % n
        seed, r = next_random(seed)
        rr = l + r % (n - l)
        seed, r = next_random(seed)
        val = 1 + r % max_val
        queries.append([l, rr, val])
    return seed, nums, queries


def main():
    shown = [
        min_zero_array([2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]),
        min_zero_array([4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]),
        min_zero_array([1, 2, 3, 2, 1], [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 4, 1]]),
        min_zero_array([1, 2, 3, 2, 6], [[0, 1, 1], [0, 2, 1], [1, 4, 2], [4, 4, 4], [3, 4, 1], [4, 4, 5]]),
        min_zero_array([0, 0], [[0, 1, 1]]),
        min_zero_array([0], [[0, 0, 1]]),
        min_zero_array([1], [[0, 0, 1]]),
        min_zero_array([1], [[0, 0, 2]]),
        min_zero_array([3], [[0, 0, 1], [0, 0, 2]]),
        min_zero_array([3], [[0, 0, 2], [0, 0, 1]]),
        min_zero_array([5], [[0, 0, 2], [0, 0, 2], [0, 0, 1]]),
        min_zero_array([2, 3], [[0, 0, 2], [1, 1, 3]]),
        min_zero_array([2, 3], [[0, 1, 2], [0, 1, 1]]),
        min_zero_array([10], [[0, 0, 3], [0, 0, 3], [0, 0, 4]]),
        min_zero_array([10], [[0, 0, 3], [0, 0, 3], [0, 0, 3]]),
        min_zero_array([4], [[0, 0, 4], [0, 0, 1]]),
        min_zero_array([4], [[0, 0, 1], [0, 0, 4]]),
        min_zero_array([6, 6], [[0, 1, 3], [0, 0, 3], [1, 1, 3]]),
        min_zero_array([0, 5], [[1, 1, 5]]),
        min_zero_array([7], [[0, 0, 10], [0, 0, 7]]),
        min_zero_array([9, 0, 9], [[0, 2, 9]]),
        min_zero_array([9, 9], [[0, 0, 9], [0, 1, 9]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 10, values in 0..51, q = 80
    # queries with val in 1..=10 from the LCG (seed
    # 1234567), sized so the brute arm's per-index
    # subset enumeration still finishes; the star and
    # solution arms handle the constraint maximum
    # (n = 10, values to 1000, q = 1000). The checksum
    # folds in the answer (plus one, for -1).
    seed, nums, queries = random_case(1234567, 10, 51, 80, 10)
    print(f"big case: checksum {fold_check(0, min_zero_array(nums, queries))}")
    # 1000 random cases from the LCG (seed 3489),
    # within the constraints: n in 1..6 and q in
    # 1..12 drawn first, then values in 0..13 and
    # queries with val in 1..=5 -- small values so
    # exact subset sums, already-zero arrays and
    # impossible cases are all common.
    seed = 3489
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 6
        seed, r = next_random(seed)
        q = 1 + r % 12
        seed, nums, queries = random_case(seed, n, 13, q, 5)
        check = fold_check(check, min_zero_array(nums, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
