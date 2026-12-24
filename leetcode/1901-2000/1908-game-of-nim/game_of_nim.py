#!/usr/bin/env python3
# LeetCode #1908: Game of Nim --
# Python mirror of the star arm: the xor of all pile sizes, folded
# with reduce, decides the game -- nonzero is a first-player win.
from functools import reduce
from operator import xor


def game_of_nim(piles):
    return reduce(xor, piles, 0) != 0


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536

def main():
    shown = [
        game_of_nim([1]),
        game_of_nim([1, 1]),
        game_of_nim([1, 2, 3]),
        game_of_nim([2]),
        game_of_nim([2, 2]),
        game_of_nim([1, 2]),
        game_of_nim([7, 7, 7]),
    ]
    print(" ".join(str(b).lower() for b in shown))
    seed = 1908
    big = []
    for _ in range(100000):
        seed, r = next_random(seed)
        big.append(1 + r % 100000)
    print(f"100000 piles: {str(game_of_nim(big)).lower()}")
    check = 0
    wins = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        piles = []
        for _ in range(n):
            seed, r = next_random(seed)
            piles.append(1 + r % 100)
        got = 1 if game_of_nim(piles) else 0
        wins += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {wins} first-player wins, checksum {check}")


if __name__ == "__main__":
    main()
