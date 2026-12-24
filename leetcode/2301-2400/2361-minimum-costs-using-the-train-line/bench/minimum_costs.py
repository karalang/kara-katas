#!/usr/bin/env python3
# LeetCode #2361 bench -- Python: the star arm (two-state DP)
# on 20000 random cases from the LCG: length 1..100, segment
# costs and boarding fee 1..100. Every answer is folded into
# the checksum, so the whole output list is forced.


def minimum_costs(regular, express, express_cost):
    reg = 0
    exp = 1 << 60
    costs = []
    for r, e in zip(regular, express):
        reg, exp = min(reg, exp) + r, min(reg + express_cost, exp) + e
        costs.append(min(reg, exp))
    return costs


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2361
    check = 0
    for _ in range(20000):
        seed, r = next_random(seed)
        n = 1 + r % 100
        seed, r = next_random(seed)
        fee = 1 + r % 100
        regular = []
        express = []
        for _ in range(n):
            seed, r = next_random(seed)
            regular.append(1 + r % 100)
            seed, r = next_random(seed)
            express.append(1 + r % 100)
        for got in minimum_costs(regular, express, fee):
            check = (check * 131 + got) % 1000000007
    print(f"20000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
