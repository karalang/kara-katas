#!/usr/bin/env python3
# LeetCode #3447 bench -- Python: the star arm
# (sieve over group sizes: each distinct element
# value claims its still-unclaimed multiples, in
# index order) on 16 random cases from the LCG:
# 40000 groups of 1..100000 and 40000 elements of
# 2..100000 (never 1, so the sieve never exits
# early). The checksum folds in each assigned
# index + 1. Generation is inside the timed
# region.


def assign_elements(groups, elements):
    biggest = max((abs(g) for g in groups), default=0)
    best = [-1] * (biggest + 1)
    seen = set()
    first_positive = -1
    for j, x in enumerate(elements):
        if x >= 1:
            if first_positive < 0:
                first_positive = j
            if x <= biggest and x not in seen:
                seen.add(x)
                for y in range(x, biggest + 1, x):
                    if best[y] < 0:
                        best[y] = j
                if x == 1:
                    break
    best[0] = first_positive
    return [best[abs(g)] for g in groups]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3447
    check = 0
    for _case in range(16):
        groups = []
        for _i in range(40000):
            seed, r = next_random(seed)
            groups.append(1 + r % 100000)
        elements = []
        for _j in range(40000):
            seed, r = next_random(seed)
            elements.append(2 + r % 99999)
        ans = assign_elements(groups, elements)
        for x in ans:
            check = (check * 131 + x + 1) % 1000000007
    print(f"16 queries: checksum {check}")


if __name__ == "__main__":
    main()
