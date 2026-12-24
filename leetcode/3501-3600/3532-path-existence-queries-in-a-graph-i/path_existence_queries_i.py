#!/usr/bin/env python3
# LeetCode #3532: Path Existence
# Queries in a Graph I -- Python mirror
# of the star arm: component labels from
# one scan. nums is sorted
# non-decreasing, so a gap larger than
# max_diff between consecutive nodes
# cuts the line for good -- every node
# left of the cut is at least that far
# from every node right of it -- and
# the components are exactly the runs
# between such cuts. One scan labels
# each node with its run number,
# starting a new label at every cut,
# and a query is answered by comparing
# the two labels. The out-of-constraint
# empty node list answers empty queries
# with an empty result.


def path_existence_queries_i(n, nums,
                             max_diff, queries):
    label = []
    current = 0
    for i in range(n):
        if i > 0 and nums[i] - nums[i - 1] > max_diff:
            current += 1
        label.append(current)
    answer = []
    for u, v in queries:
        answer.append(label[u] == label[v])
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    seed, r = next_random(seed)
    value = r % 6
    nums = [value]
    for _i in range(1, n):
        seed, r = next_random(seed)
        value += r % 5
        nums.append(value)
    seed, r = next_random(seed)
    max_diff = r % 5
    seed, r = next_random(seed)
    q = 1 + r % 12
    queries = []
    for _i in range(q):
        seed, r = next_random(seed)
        u = r % n
        seed, r = next_random(seed)
        v = r % n
        queries.append([u, v])
    return seed, n, nums, max_diff, queries


def big_case(seed):
    seed, r = next_random(seed)
    value = r % 10
    nums = [value]
    for _i in range(1, 300):
        seed, r = next_random(seed)
        value += r % 4
        nums.append(value)
    seed, r = next_random(seed)
    max_diff = r % 3
    queries = []
    for _i in range(300):
        seed, r = next_random(seed)
        u = r % 300
        seed, r = next_random(seed)
        v = r % 300
        queries.append([u, v])
    return seed, 300, nums, max_diff, queries


def fold_answer(check, answer):
    for b in answer:
        bit = 1 if b else 0
        check = (check * 131 + bit + 1) % 1000000007
    return check


def render(answer):
    parts = [str(b).lower() for b in answer]
    return "[" + ",".join(parts) + "]"


def main():
    ns = [2, 4, 1, 1, 5, 5, 4, 4, 3, 6, 6, 3,
          0, 4]
    max_diffs = [1, 2, 0, 0, 0, 2, 2, 0,
                 100000, 1, 0, 1, 0, 3]
    nums_cases = [
        [1, 3],
        [2, 5, 6, 8],
        [0],
        [100000],
        [7, 7, 7, 7, 7],
        [0, 2, 4, 6, 8],
        [0, 2, 5, 7],
        [0, 1, 2, 3],
        [0, 50000, 100000],
        [0, 1, 10, 11, 20, 21],
        [0, 0, 0, 5, 5, 9],
        [1, 2, 3],
        [],
        [0, 3, 4, 9],
    ]
    query_cases = [
        [[0, 0], [0, 1]],
        [[0, 1], [0, 2], [1, 3], [2, 3]],
        [[0, 0]],
        [[0, 0], [0, 0]],
        [[0, 4], [4, 0], [2, 2]],
        [[0, 4], [0, 3]],
        [[0, 1], [1, 2], [2, 3], [0, 3]],
        [[0, 0], [0, 1], [3, 3], [1, 2]],
        [[0, 2], [2, 0]],
        [[0, 1], [1, 2], [2, 3], [3, 4],
         [4, 5], [0, 5]],
        [[0, 2], [2, 3], [3, 4], [4, 5]],
        [],
        [],
        [[2, 0], [3, 3], [0, 3], [3, 1]],
    ]
    shown = []
    for i in range(len(ns)):
        shown.append(render(
            path_existence_queries_i(
                ns[i], nums_cases[i],
                max_diffs[i], query_cases[i])))
    print(" ".join(shown))
    # The big case: 10 cases from the LCG
    # (seed 1234567), generated as in
    # big_case, every answer bit folded
    # into the checksum.
    seed = 1234567
    check = 0
    for _case in range(10):
        seed, n, nums, max_diff, queries = \
            big_case(seed)
        check = fold_answer(
            check,
            path_existence_queries_i(
                n, nums, max_diff, queries))
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed
    # 3532), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3532
    check = 0
    for _case in range(1000):
        seed, n, nums, max_diff, queries = \
            random_case(seed)
        check = fold_answer(
            check,
            path_existence_queries_i(
                n, nums, max_diff, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
