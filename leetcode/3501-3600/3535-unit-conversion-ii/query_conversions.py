#!/usr/bin/env python3
# LeetCode #3535: Unit Conversion II --
# Python mirror of the star arm: root
# potentials plus a modular-inverse
# ratio per query. One DFS over the
# (target, factor) children lists gives
# pot[x], how many units of x equal 1
# unit of 0, modulo 1_000_000_007; a
# query [a, b] answers pot[b] / pot[a],
# the division done with Python's
# built-in modular inverse pow(pot[a],
# MOD - 2, MOD) where the Kara arm hand-
# writes the square-and-multiply (Kara
# has no pow_mod / mod_inverse; probed
# E0100 / E0236). A seen flag, not the
# potential value, marks visited units.
# The out-of-constraint empty
# conversions list still answers queries
# about unit 0, and an empty query list
# answers [].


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


def build_tree(seed, n):
    conversions = []
    for unit in range(1, n):
        seed, r = next_random(seed)
        parent = r % unit
        seed, hi = next_random(seed)
        seed, lo = next_random(seed)
        factor = 1 + (hi * 32768 + lo) % 1000000000
        conversions.append([parent, unit, factor])
    seed = shuffle_edges(conversions, seed)
    return seed, conversions


def build_queries(seed, n, q):
    queries = []
    for _query in range(q):
        seed, r = next_random(seed)
        a = r % n
        seed, r = next_random(seed)
        b = r % n
        queries.append([a, b])
    return seed, queries


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 11
    seed, conversions = build_tree(seed, n)
    seed, r = next_random(seed)
    q = 1 + r % 12
    seed, queries = build_queries(seed, n, q)
    return seed, conversions, queries


def big_case():
    seed, conversions = build_tree(1234567, 400)
    _seed, queries = build_queries(seed, 400, 400)
    return conversions, queries


def fold_answer(check, answer):
    folded = check
    for value in answer:
        folded = (folded * 131
                  + value) % 1000000007
    return (folded * 131
            + len(answer)) % 1000000007


def show(answer):
    return "[" + ",".join(str(v) for v in answer) + "]"


def main():
    cases = [
        [[0, 1, 2], [0, 2, 6]],
        [[0, 1, 2], [0, 2, 6], [0, 3, 8],
         [2, 4, 2], [2, 5, 4], [3, 6, 3]],
        [[0, 1, 1]],
        [[0, 1, 1000000000]],
        [[0, 1, 1000000000],
         [1, 2, 1000000000]],
        [[1, 2, 3], [0, 1, 2]],
        [[0, 1, 2], [0, 2, 3], [0, 3, 4],
         [0, 4, 5]],
        [[0, 1, 1], [1, 2, 1], [2, 3, 1]],
        [[0, 1, 10], [1, 2, 10], [2, 3, 10],
         [0, 4, 7]],
        [],
        [[0, 1, 2]],
        [[0, 2, 5], [0, 1, 3]],
        [[0, 1, 123456789],
         [1, 2, 987654321]],
    ]
    query_cases = [
        [[1, 2], [1, 0]],
        [[1, 2], [0, 4], [6, 5], [4, 6],
         [6, 1]],
        [[0, 1], [1, 0], [0, 0], [1, 1]],
        [[0, 1], [1, 0]],
        [[0, 2], [2, 0], [1, 2], [2, 1]],
        [[2, 0], [0, 2], [2, 1]],
        [[1, 4], [4, 1], [2, 3], [0, 4]],
        [[3, 0], [0, 3]],
        [[3, 4], [4, 3], [3, 0], [1, 3]],
        [[0, 0]],
        [],
        [[1, 2], [2, 1]],
        [[0, 2], [2, 0], [2, 1]],
    ]
    shown = [show(query_conversions(c, q))
             for c, q in zip(cases, query_cases)]
    print(" ".join(shown))
    big_conversions, big_queries = big_case()
    print(f"big case: checksum "
          f"{fold_answer(0, query_conversions(big_conversions, big_queries))}")
    # 1000 random cases from the LCG (seed
    # 3535), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3535
    check = 0
    for _case in range(1000):
        seed, conversions, queries = (
            random_case(seed))
        check = fold_answer(
            check,
            query_conversions(conversions,
                              queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
