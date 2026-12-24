#!/usr/bin/env python3
# LeetCode #3525 bench -- Python: the star
# arm (iterative segment tree over
# residues, node = segment product mod k
# plus per-residue prefix counts) on 20
# rounds of n = 50000, k = 5, 20000
# queries (the constraint maximum) with
# values in 1..=1000 from the LCG (seed
# 3525). Per round generation draws the
# array first, then per query index,
# value, start, x; generation is inside
# the timed region. The checksum folds in
# every query answer.


def merge_nodes(lp, lc, rp, rc, k):
    c = lc[:]
    for r in range(k):
        c[(lp * r) % k] += rc[r]
    return (lp * rp) % k, c


def find_x_value(nums, k, queries):
    n = len(nums)
    ans = []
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
    qi = 0
    while qi < len(queries):
        index = queries[qi]
        value = queries[qi + 1]
        start = queries[qi + 2]
        x = queries[qi + 3]
        qi += 4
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


def main():
    seed = 3525
    check = 0
    for _round in range(20):
        nums = []
        for _i in range(50000):
            seed, r = next_random(seed)
            nums.append(1 + r % 1000)
        queries = []
        for _i in range(20000):
            seed, r = next_random(seed)
            queries.append(r % 50000)
            seed, r = next_random(seed)
            queries.append(1 + r % 1000)
            seed, r = next_random(seed)
            queries.append(r % 50000)
            seed, r = next_random(seed)
            queries.append(r % 5)
        ans = find_x_value(nums, 5, queries)
        for a in ans:
            check = (check * 131 + a) % 1000000007
    print(f"20 rounds: checksum {check}")


if __name__ == "__main__":
    main()
