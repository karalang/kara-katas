#!/usr/bin/env python3
# LeetCode #2505 bench -- Python: the star arm (set-bit counts
# with pair carries) on 100 random cases from the LCG:
# 1..32768 elements each, values 0..1000000000 built from two
# LCG draws (the high draw shifted up 15 bits, OR the low
# draw, modulo 1000000001).


def subsequence_sum_or(nums):
    counts = [0] * 64
    for x in nums:
        v = x
        while v != 0:
            counts[(v & -v).bit_length() - 1] += 1
            v &= v - 1
    ans = 0
    for bit in range(63):
        if counts[bit] > 0:
            ans |= 1 << bit
        counts[bit + 1] += counts[bit] // 2
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2505
    check = 0
    for _ in range(100):
        seed, r = next_random(seed)
        n = 1 + r % 32768
        nums = []
        for _ in range(n):
            seed, hi = next_random(seed)
            seed, lo = next_random(seed)
            nums.append(((hi << 15) | lo) % 1000000001)
        got = subsequence_sum_or(nums)
        check = (check * 131 + got) % 1000000007
    print(f"100 random cases: checksum {check}")


if __name__ == "__main__":
    main()
