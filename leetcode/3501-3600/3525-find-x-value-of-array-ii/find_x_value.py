#!/usr/bin/env python3
# LeetCode #3525: Find X Value of
# Array II -- Python mirror of the star
# arm: an iterative segment tree over
# residues. A node stores the product of
# its segment modulo k and, per residue,
# how many non-empty prefixes of the
# segment have that product. Merging
# shifts the right part's prefix residues
# by the left part's whole product. Each
# query updates one leaf, rebuilds
# O(log n) ancestors, merges the nodes
# covering [start, n) in order, and reads
# count[x].


def merge_nodes(lp, lc, rp, rc, k):
    c = lc[:]
    for r in range(k):
        c[(lp * r) % k] += rc[r]
    return (lp * rp) % k, c


def find_x_value(nums, k, queries):
    n = len(nums)
    ans = []
    if n == 0:
        return [0] * len(queries)
    size = 1
    while size < n:
        size *= 2
    prod = [1 % k] * (2 * size)
    cnt = [[0] * 5 for _ in range(2 * size)]
    for i in range(n):
        v = nums[i] % k
        prod[size + i] = v
        cnt[size + i][v] = 1
    for node in range(size - 1, 0, -1):
        prod[node], cnt[node] = merge_nodes(
            prod[2 * node], cnt[2 * node],
            prod[2 * node + 1], cnt[2 * node + 1], k)
    for index, value, start, x in queries:
        leaf = size + index
        v = value % k
        prod[leaf] = v
        cnt[leaf] = [0] * 5
        cnt[leaf][v] = 1
        up = leaf // 2
        while up >= 1:
            prod[up], cnt[up] = merge_nodes(
                prod[2 * up], cnt[2 * up],
                prod[2 * up + 1], cnt[2 * up + 1], k)
            up //= 2
        left_prod, left_cnt = 1 % k, [0] * 5
        right_prod, right_cnt = 1 % k, [0] * 5
        l, r = size + start, size + n
        while l < r:
            if l % 2 == 1:
                left_prod, left_cnt = merge_nodes(
                    left_prod, left_cnt,
                    prod[l], cnt[l], k)
                l += 1
            if r % 2 == 1:
                r -= 1
                right_prod, right_cnt = merge_nodes(
                    prod[r], cnt[r],
                    right_prod, right_cnt, k)
            l //= 2
            r //= 2
        _p, c = merge_nodes(left_prod, left_cnt,
                            right_prod, right_cnt, k)
        ans.append(c[x])
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    seed, r = next_random(seed)
    k = 1 + r % 5
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 10)
    seed, r = next_random(seed)
    qn = 1 + r % 12
    queries = []
    for _i in range(qn):
        seed, r = next_random(seed)
        index = r % n
        seed, r = next_random(seed)
        value = 1 + r % 10
        seed, r = next_random(seed)
        start = r % n
        seed, r = next_random(seed)
        x = r % k
        queries.append([index, value, start, x])
    return seed, (nums, k, queries)


def big_case():
    seed = 1234567
    n, k = 60, 5
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(1 + r % 1000)
    queries = []
    for _i in range(60):
        seed, r = next_random(seed)
        index = r % n
        seed, r = next_random(seed)
        value = 1 + r % 1000
        seed, r = next_random(seed)
        start = r % n
        seed, r = next_random(seed)
        x = r % k
        queries.append([index, value, start, x])
    return nums, k, queries


def fold_answers(check, ans):
    for a in ans:
        check = (check * 131 + a) % 1000000007
    return check


def main():
    cases = [
        ([1, 2, 3, 4, 5], 3,
         [[2, 2, 0, 2], [3, 3, 3, 0], [0, 1, 0, 1]]),
        ([1, 2, 4, 8, 16, 32], 4,
         [[0, 2, 0, 2], [0, 2, 0, 1]]),
        ([1, 1, 2, 1, 1], 2, [[2, 1, 0, 1]]),
        ([5], 5,
         [[0, 5, 0, 0], [0, 3, 0, 3], [0, 3, 0, 0]]),
        ([2, 2, 2], 4,
         [[0, 2, 0, 0], [0, 2, 0, 2], [2, 3, 1, 2]]),
        ([7, 8], 1, [[0, 9, 0, 0], [1, 1, 1, 0]]),
        ([1000000000, 999999999], 5,
         [[0, 1000000000, 0, 0], [0, 4, 0, 4]]),
        ([3, 1, 4, 1, 5], 5,
         [[4, 2, 2, 4], [0, 5, 3, 0]]),
    ]
    groups = [" ".join(str(a) for a in
                        find_x_value(nums, k, queries))
              for nums, k, queries in cases]
    print(" | ".join(groups))
    nums, k, queries = big_case()
    print(f"big case: checksum "
          f"{fold_answers(0, find_x_value(nums, k, queries))}")
    # 1000 random cases from the LCG (seed
    # 3525), generated as in random_case.
    seed = 3525
    check = 0
    for _case in range(1000):
        seed, (nums, k, queries) = random_case(seed)
        check = fold_answers(
            check, find_x_value(nums, k, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
