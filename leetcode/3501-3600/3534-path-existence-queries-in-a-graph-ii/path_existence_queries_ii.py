#!/usr/bin/env python3
# LeetCode #3534: Path Existence
# Queries in a Graph II -- Python
# mirror of the star arm: sort by
# value, then binary lifting on
# farthest-reach jumps. Nodes i and j
# are joined by an edge exactly when
# |nums[i] - nums[j]| <= max_diff, and
# each query asks for the fewest edges
# on a path between its two nodes, or
# -1 when no path exists (a node to
# itself is 0). In sorted-by-value
# order one edge from position p
# reaches up to reach[p], the farthest
# position whose value is at most
# vals[p] + max_diff, found for all p
# with a two-pointer sweep; a shortest
# path always jumps as far as possible,
# so binary lifting over reach counts
# the jumps in O(log n) per query.
# Positions split into components
# wherever a sorted gap exceeds
# max_diff; queries across components
# answer -1. The out-of-constraint
# empty graph and empty query list
# answer [].


def path_existence_queries_ii(n, nums,
                              max_diff, queries):
    pairs = sorted((nums[i], i)
                   for i in range(n))
    vals = [value for value, _i in pairs]
    pos = [0] * n
    for p in range(n):
        pos[pairs[p][1]] = p
    comp = []
    reach = []
    r = 0
    for p in range(n):
        if p == 0:
            comp.append(0)
        elif vals[p] - vals[p - 1] > max_diff:
            comp.append(comp[p - 1] + 1)
        else:
            comp.append(comp[p - 1])
        if r < p:
            r = p
        while (r + 1 < n
               and vals[r + 1] - vals[p]
               <= max_diff):
            r += 1
        reach.append(r)
    levels = 1
    power = 2
    while power <= n:
        levels += 1
        power *= 2
    pow2 = [1]
    for _k in range(1, levels):
        pow2.append(pow2[-1] * 2)
    up = [reach]
    for k in range(1, levels):
        prev = up[k - 1]
        up.append([prev[prev[p]]
                   for p in range(n)])
    answers = []
    for a, b in queries:
        lo = pos[a]
        hi = pos[b]
        if lo > hi:
            lo, hi = hi, lo
        if lo == hi:
            answers.append(0)
        elif comp[lo] != comp[hi]:
            answers.append(-1)
        else:
            cur = lo
            steps = 0
            for kk in range(levels):
                k = levels - 1 - kk
                if up[k][cur] < hi:
                    cur = up[k][cur]
                    steps += pow2[k]
            answers.append(steps + 1)
    return answers


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def fold_answer(check, answer):
    return (check * 131 + answer + 2) % 1000000007


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(r % 21)
    seed, r = next_random(seed)
    max_diff = r % 7
    seed, r = next_random(seed)
    q = 1 + r % 12
    queries = []
    for _i in range(q):
        seed, r = next_random(seed)
        a = r % n
        seed, r = next_random(seed)
        queries.append([a, r % n])
    return seed, n, nums, max_diff, queries


def main():
    ns = [5, 5, 3, 1, 2, 2, 4, 5, 6, 4, 3,
          3, 0, 2, 2, 7, 5, 4]
    nums_cases = [
        [1, 8, 3, 4, 2],
        [5, 3, 1, 9, 10],
        [3, 6, 1],
        [0],
        [0, 5],
        [0, 6],
        [7, 7, 7, 9],
        [40, 0, 30, 10, 20],
        [8, 0, 5, 2, 6, 3],
        [0, 1, 10, 11],
        [4, 4, 4],
        [3, 1, 2],
        [],
        [0, 100000],
        [0, 100000],
        [60, 50, 40, 30, 20, 10, 0],
        [4, 0, 2, 1, 3],
        [0, 0, 5, 5],
    ]
    max_diffs = [3, 2, 1, 0, 5, 5, 0, 10, 3,
                 1, 0, 10, 0, 100000, 99999,
                 15, 2, 4]
    queries_cases = [
        [[0, 3], [2, 4]],
        [[0, 1], [0, 2], [2, 3], [4, 3]],
        [[0, 0], [0, 1], [1, 2]],
        [[0, 0]],
        [[0, 1], [1, 0]],
        [[0, 1]],
        [[0, 2], [0, 3], [3, 3]],
        [[1, 0], [1, 2], [0, 1]],
        [[1, 0], [1, 4], [0, 1]],
        [[0, 3], [0, 1], [2, 3]],
        [[0, 2], [2, 0]],
        [],
        [],
        [[0, 1]],
        [[0, 1]],
        [[6, 0], [0, 6], [6, 3]],
        [[1, 0]],
        [[0, 3], [0, 1], [2, 3]],
    ]
    shown = []
    for i in range(len(ns)):
        answers = path_existence_queries_ii(
            ns[i], nums_cases[i], max_diffs[i],
            queries_cases[i])
        shown.append(
            "[" + ",".join(str(v)
                           for v in answers)
            + "]")
    print(" ".join(shown))
    # The big case: 10 graphs of n = 400
    # with values in 0..2000 and
    # max_diff = 25, 400 queries each,
    # all drawn from the LCG (seed
    # 1234567: the 400 values, then the
    # 400 endpoint pairs), every answer
    # folded into the checksum.
    seed = 1234567
    check = 0
    for _round in range(10):
        nums = []
        for _i in range(400):
            seed, r = next_random(seed)
            nums.append(r % 2000)
        queries = []
        for _i in range(400):
            seed, r = next_random(seed)
            a = r % 400
            seed, r = next_random(seed)
            queries.append([a, r % 400])
        answers = path_existence_queries_ii(
            400, nums, 25, queries)
        for answer in answers:
            check = fold_answer(check, answer)
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed
    # 3534), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3534
    check = 0
    for _case in range(1000):
        (seed, n, nums, max_diff,
         queries) = random_case(seed)
        answers = path_existence_queries_ii(
            n, nums, max_diff, queries)
        for answer in answers:
            check = fold_answer(check, answer)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
