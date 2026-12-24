#!/usr/bin/env python3
# LeetCode #3513 bench -- Python: the star arm
# (the closed form in n alone: n for n <= 2,
# else 1 << n.bit_length(), the smallest
# power of two above n) on 200000 cases whose
# lengths n are drawn from 1..=100000 from the
# LCG (seed 3513; each length combining two
# LCG outputs, since one output spans only
# 0..32767). The permutation 1..=n is implied
# by n and no array is constructed, so the
# bench measures the closed form over n
# values plus generation and the checksum
# fold, which are comparable shares.
# Generation is inside the timed region. The
# checksum folds in each answer.


def unique_xor_triplets(n):
    if n <= 2:
        return n
    return 1 << n.bit_length()


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def next_n(seed):
    seed, hi = next_random(seed)
    seed, lo = next_random(seed)
    return seed, 1 + (hi * 32768 + lo) % 100000


def main():
    seed = 3513
    check = 0
    for _case in range(200000):
        seed, n = next_n(seed)
        got = unique_xor_triplets(n)
        check = (check * 131 + got) % 1000000007
    print(f"200000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
