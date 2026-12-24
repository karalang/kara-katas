#!/usr/bin/env python3
# LeetCode #2445: Number of Nodes With Value One -- Python
# mirror of the star arm: parity to the root. Queries fold
# into a difference array on the tree (a cancelling pair
# vanishes), then one DFS from the root carries the parity
# accumulated so far, which is each node's final value.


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


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 30
    seed, r = next_random(seed)
    qlen = r % 31
    queries = []
    for _ in range(qlen):
        seed, r = next_random(seed)
        queries.append(1 + r % n)
    return seed, n, queries


def main():
    shown = [
        number_of_nodes(5, [1, 2, 5]),
        number_of_nodes(3, [2, 3, 3]),
        number_of_nodes(1, [1]),
        number_of_nodes(1, []),
        number_of_nodes(7, [2, 3]),
        number_of_nodes(7, [1]),
        number_of_nodes(7, [1, 1]),
        number_of_nodes(6, [2, 4, 2]),
        number_of_nodes(1, [1, 1, 1]),
        number_of_nodes(7, [4, 5, 6, 7]),
        number_of_nodes(7, [2, 2, 3]),
        number_of_nodes(10, [3]),
        number_of_nodes(10, [2]),
        number_of_nodes(100000, [1]),
        number_of_nodes(100000, [100000]),
        number_of_nodes(15, [2, 3, 6]),
    ]
    print(" ".join(str(v) for v in shown))
    # the big line: for n = 1..10, every subset of nodes
    # queried exactly once (bitmask codes) -- 2046 combos
    check = 0
    total = 0
    for n in range(1, 11):
        for mask in range(2 ** n):
            queries = []
            bit = 1
            for v in range(1, n + 1):
                if (mask // bit) % 2 == 1:
                    queries.append(v)
                bit *= 2
            got = number_of_nodes(n, queries)
            total += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 2046 combos, {total} ones in all, checksum {check}")
    seed = 2445
    check = 0
    total = 0
    for _ in range(2000):
        seed, n, queries = random_case(seed)
        got = number_of_nodes(n, queries)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} ones in all, checksum {check}")


if __name__ == "__main__":
    main()
