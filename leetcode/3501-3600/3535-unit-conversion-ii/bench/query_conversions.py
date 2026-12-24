#!/usr/bin/env python3
# LeetCode #3535 bench -- Python: the
# star arm (root potentials plus a
# modular-inverse ratio per query) on
# 10 trees of 50000 units with 50000
# queries each. Each tree is a random
# recursive tree from the LCG (seed
# 3535): unit i picks a parent below i
# and a factor in 1..=10^9 from two
# draws, then the edges are shuffled,
# then each query end is drawn from two
# LCG draws combined modulo 50000.
# Generation is inside the timed region.
# The checksum folds in every query
# answer, then the answer length, per
# tree. The inverse uses Python's
# built-in pow(pot[a], MOD - 2, MOD).


def query_conversions(conversions, queries):
    n = len(conversions) + 1
    children = [[] for _ in range(n)]
    for source, target, factor in conversions:
        children[source].append((target, factor))
    pot = [0] * n
    seen = [False] * n
    pot[0] = 1
    seen[0] = True
    stack = [0]
    while stack:
        unit = stack.pop()
        for target, factor in children[unit]:
            if not seen[target]:
                seen[target] = True
                pot[target] = (pot[unit] * factor
                               % 1000000007)
                stack.append(target)
    return [pot[b] * pow(pot[a], 1000000005,
                          1000000007) % 1000000007
            for a, b in queries]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def shuffle_edges(conversions, seed):
    i = len(conversions) - 1
    while i > 0:
        seed, r = next_random(seed)
        j = r % (i + 1)
        conversions[i], conversions[j] = (
            conversions[j], conversions[i])
        i -= 1
    return seed


def fold_answer(check, answer):
    folded = check
    for value in answer:
        folded = (folded * 131
                  + value) % 1000000007
    return (folded * 131
            + len(answer)) % 1000000007


def main():
    seed = 3535
    check = 0
    for _tree in range(10):
        conversions = []
        for unit in range(1, 50000):
            seed, r = next_random(seed)
            parent = r % unit
            seed, hi = next_random(seed)
            seed, lo = next_random(seed)
            factor = (1 + (hi * 32768 + lo)
                      % 1000000000)
            conversions.append([parent, unit, factor])
        seed = shuffle_edges(conversions, seed)
        queries = []
        for _query in range(50000):
            seed, hi_a = next_random(seed)
            seed, lo_a = next_random(seed)
            a = (hi_a * 32768 + lo_a) % 50000
            seed, hi_b = next_random(seed)
            seed, lo_b = next_random(seed)
            b = (hi_b * 32768 + lo_b) % 50000
            queries.append([a, b])
        check = fold_answer(
            check,
            query_conversions(conversions,
                              queries))
    print(f"10 trees: checksum {check}")


if __name__ == "__main__":
    main()
