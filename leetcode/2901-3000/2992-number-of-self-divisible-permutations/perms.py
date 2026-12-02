# LeetCode #2992: Number of Self-Divisible Permutations -- the mirror of
# perms.kara: places filled left to right, so the set of values already
# placed fixes the next place, one past its size; ways counted over the
# 2^n sets.
from math import gcd


def self_divisible_permutation_count(n):
    full = 1 << n
    ways = [0] * full
    ways[0] = 1
    for mask in range(full):
        if ways[mask] == 0:
            continue
        place = bin(mask).count("1") + 1
        for v in range(1, n + 1):
            if mask & (1 << (v - 1)) == 0 and gcd(v, place) == 1:
                ways[mask | (1 << (v - 1))] += ways[mask]
    return ways[full - 1]


def main():
    print(f"{self_divisible_permutation_count(1)} {self_divisible_permutation_count(2)} {self_divisible_permutation_count(3)}")
    counts = [self_divisible_permutation_count(n) for n in range(1, 13)]
    print("[" + ", ".join(map(str, counts)) + "]")
    check = 0
    for c in counts:
        check = (check * 31 + c) % 1000000007
    print(f"n from 1 to 12: total {sum(counts)}, checksum {check}")


main()
