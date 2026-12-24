#!/usr/bin/env python3
# LeetCode #3513: Number of Unique XOR
# Triplets I -- Python mirror of the star arm:
# the closed form in n alone, 1 shifted by
# n's bit_length (the smallest power of two
# above n) once n >= 3.


def unique_xor_triplets(nums):
    n = len(nums)
    if n <= 2:
        return n
    return 1 << n.bit_length()


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# The permutation 1..=n, Fisher-Yates shuffled
# from the end with the LCG.
def random_perm(seed, n):
    nums = list(range(1, n + 1))
    i = n - 1
    while i > 0:
        seed, r = next_random(seed)
        j = r % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
        i -= 1
    return seed, nums


def main():
    cases = [
        [1, 2],
        [3, 1, 2],
        [],
        [1],
        [2, 1],
        [2, 3, 1],
        [4, 1, 3, 2],
        [5, 3, 1, 4, 2],
        [6, 1, 5, 2, 4, 3],
        [7, 3, 6, 1, 5, 2, 4],
        [8, 1, 7, 2, 6, 3, 5, 4],
    ]
    shown = [unique_xor_triplets(nums) for nums in cases]
    print(" ".join(str(x) for x in shown))
    # the big case: a shuffled permutation of
    # length 60 from the LCG (seed 1234567),
    # still small enough for the brute arm's
    # triple loop on the identical generation.
    seed, big = random_perm(1234567, 60)
    print(f"big case: checksum {fold_check(0, unique_xor_triplets(big))}")
    # 1000 random cases from the LCG (seed
    # 3513), within the constraints: length in
    # 1..=12 drawn first, then the permutation
    # 1..=n shuffled.
    seed = 3513
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        seed, nums = random_perm(seed, n)
        check = fold_check(check, unique_xor_triplets(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
