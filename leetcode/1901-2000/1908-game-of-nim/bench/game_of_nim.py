#!/usr/bin/env python3
# LeetCode #1908 bench -- Python: the star arm (xor fold by reduce)
# on 200 rounds of 100000 piles of 1 to 100000 stones from the LCG.
from functools import reduce
from operator import xor


def game_of_nim(piles):
    return reduce(xor, piles, 0) != 0


def main():
    seed = 1908
    check = 0
    for _ in range(200):
        piles = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            piles.append(1 + (seed // 65536) % 100000)
        got = 1 if game_of_nim(piles) else 0
        check = (check * 131 + got) % 1000000007
    print(f"200 rounds of 100000 piles: checksum {check}")


if __name__ == "__main__":
    main()
