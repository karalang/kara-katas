#!/usr/bin/env python3
# LeetCode #3532 bench -- Python: the
# star arm (component labels from one
# scan) on 100 instances of n = 50000
# with 50000 queries each. nums[i] =
# i + 4 * (i // 100) + start, so gaps
# are 1 inside each block of 100 nodes
# and 5 across a block boundary; with
# max_diff = 1 the components are
# exactly those blocks. start is drawn
# per instance from the LCG (seed 3532,
# taken mod 1000). Queries take u =
# (start + i * 99991) % 50000 (a coprime
# step, so u permutes the nodes) and
# v = u + offset with offset =
# (i * 37 + start) % 201 - 100, clamped
# to 0..49999, so about half the
# queries stay inside one block.
# Generation is inside the timed
# region. The checksum folds in each
# instance's true count.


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


def fold_answer(check, answer):
    return (check * 131 + answer + 1) % 1000000007


def main():
    seed = 3532
    check = 0
    for _instance in range(100):
        seed, r = next_random(seed)
        start = r % 1000
        nums = []
        for i in range(50000):
            nums.append(i + 4 * (i // 100) + start)
        queries = []
        for i in range(50000):
            u = (start + i * 99991) % 50000
            offset = (i * 37 + start) % 201 - 100
            v = u + offset
            if v < 0:
                v = 0
            if v > 49999:
                v = 49999
            queries.append([u, v])
        answer = path_existence_queries_i(
            50000, nums, 1, queries)
        true_count = 0
        for b in answer:
            if b:
                true_count += 1
        check = fold_answer(check, true_count)
    print(f"100 instances: checksum {check}")


if __name__ == "__main__":
    main()
