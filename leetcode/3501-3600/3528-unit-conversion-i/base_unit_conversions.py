#!/usr/bin/env python3
# LeetCode #3528: Unit Conversion I --
# Python mirror of the star arm: adjacency
# lists plus an iterative DFS from unit 0.
# The conversions form a directed tree
# rooted at 0, so a unit's answer is the
# product of the factors along its root
# path, modulo 1_000_000_007: a child's
# answer is its parent's answer times the
# edge factor. A seen flag, not the answer
# value, marks visited units. The
# out-of-constraint empty conversions list
# answers [1] (just unit 0).


def base_unit_conversions(conversions):
    n = len(conversions) + 1
    children = [[] for _ in range(n)]
    for source, target, factor in conversions:
        children[source].append((target, factor))
    ans = [0] * n
    seen = [False] * n
    ans[0] = 1
    seen[0] = True
    stack = [0]
    while stack:
        unit = stack.pop()
        for target, factor in children[unit]:
            if not seen[target]:
                seen[target] = True
                ans[target] = (ans[unit] * factor
                               % 1000000007)
                stack.append(target)
    return ans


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


def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 11
    return build_tree(seed, n)


def big_case():
    _seed, conversions = build_tree(1234567, 400)
    return conversions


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
        [[0, 1, 2], [1, 2, 3]],
        [[0, 1, 2], [0, 2, 3], [1, 3, 4],
         [1, 4, 5], [2, 5, 2], [4, 6, 3],
         [5, 7, 4]],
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
        [[0, 2, 5], [0, 1, 3]],
        [[0, 1, 123456789],
         [1, 2, 987654321]],
    ]
    shown = [show(base_unit_conversions(c))
             for c in cases]
    print(" ".join(shown))
    print(f"big case: checksum "
          f"{fold_answer(0, base_unit_conversions(big_case()))}")
    # 1000 random cases from the LCG (seed
    # 3528), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3528
    check = 0
    for _case in range(1000):
        seed, conversions = random_case(seed)
        check = fold_answer(
            check,
            base_unit_conversions(conversions))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
