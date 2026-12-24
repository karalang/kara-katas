#!/usr/bin/env python3
# LeetCode #2445 bench -- Python: the star arm (parity to
# the root) on 200 random cases from the LCG: 1..100000 nodes and 1..100000 queries each.


def count_from(v, parity, n, flip):
    here = parity ^ flip[v]
    total = here
    if 2 * v <= n:
        total += count_from(2 * v, here, n, flip)
    if 2 * v + 1 <= n:
        total += count_from(2 * v + 1, here, n, flip)
    return total


def number_of_nodes(n, queries):
    flip = [0] * (n + 1)
    for q in queries:
        flip[q] ^= 1
    return count_from(1, 0, n, flip)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2445
    check = 0
    for _ in range(200):
        seed, r = next_random(seed)
        n = 1 + r % 100000
        seed, r = next_random(seed)
        qlen = 1 + r % 100000
        queries = []
        for _ in range(qlen):
            seed, r = next_random(seed)
            queries.append(1 + r % n)
        got = number_of_nodes(n, queries)
        check = (check * 131 + got) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
