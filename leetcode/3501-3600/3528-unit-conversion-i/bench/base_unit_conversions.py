#!/usr/bin/env python3
# LeetCode #3528 bench -- Python: the star
# arm (adjacency lists plus an iterative
# DFS from unit 0) on 20 trees of 50000
# units. Each tree is a random recursive
# tree from the LCG (seed 3528): unit i
# picks a parent below i and a factor in
# 1..=10^9 from two draws, then the edges
# are shuffled. Generation is inside the
# timed region. The checksum folds in
# every unit's answer, then the answer
# length, per tree.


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


def fold_answer(check, answer):
    folded = check
    for value in answer:
        folded = (folded * 131
                  + value) % 1000000007
    return (folded * 131
            + len(answer)) % 1000000007


def main():
    seed = 3528
    check = 0
    for _tree in range(20):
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
        check = fold_answer(
            check,
            base_unit_conversions(conversions))
    print(f"20 trees: checksum {check}")


if __name__ == "__main__":
    main()
