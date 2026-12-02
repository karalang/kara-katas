# LeetCode #2992: Number of Self-Divisible Permutations -- the bench: ★
# over every n from 1 to 12, LeetCode's most, 3000 rounds.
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
    rounds = 3000
    check = 0
    for rnd in range(rounds):
        for n in range(1, 13):
            check = (check * 31 + self_divisible_permutation_count(n) + rnd) % 1000000007
    print(f"n from 1 to 12, {rounds} rounds: checksum {check}")


main()
