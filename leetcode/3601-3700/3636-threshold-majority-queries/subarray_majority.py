#!/usr/bin/env python3
# LeetCode #3636: Threshold Majority
# Queries -- the star arm mirrored in
# Python. Each query [l, r, threshold]
# asks for the element of nums[l..r]
# with the highest frequency (the
# smallest such element on a tie),
# provided that frequency is at least
# threshold, and -1 otherwise.
#
# Sqrt decomposition, as in the Kara
# star arm: values compressed to ids in
# sorted order, a sorted position list
# per id, blocks of about sqrt(n), and
# the mode of every pair of whole
# blocks precomputed. A query prices
# exactly, by binary search in the
# position lists, every distinct id in
# the partial edge blocks plus the
# precomputed mode of the whole blocks
# between them; an id occurring only in
# the middle is dominated by that mode,
# and an id occurring in an edge is
# already priced with its middle
# occurrences included. An empty nums
# answers -1 per query. Output is
# byte-identical to
# subarray_majority.kara.
#


def majority_compress(nums):
    values = []
    for v in sorted(nums):
        if not values or values[-1] != v:
            values.append(v)
    ids = []
    for v in nums:
        lo, hi = 0, len(values)
        while lo < hi:
            mid = (lo + hi) // 2
            if values[mid] < v:
                lo = mid + 1
            else:
                hi = mid
        ids.append(lo)
    return values, ids


def majority_count(positions, id_, l, r):
    pos = positions[id_]
    lo, hi = 0, len(pos)
    while lo < hi:
        mid = (lo + hi) // 2
        if pos[mid] < l:
            lo = mid + 1
        else:
            hi = mid
    first = lo
    lo, hi = first, len(pos)
    while lo < hi:
        mid = (lo + hi) // 2
        if pos[mid] <= r:
            lo = mid + 1
        else:
            hi = mid
    return lo - first


def subarray_majority(nums, queries):
    n = len(nums)
    if n == 0:
        return [-1] * len(queries)
    values, ids = majority_compress(nums)
    m = len(values)
    positions = [[] for _ in range(m)]
    for i in range(n):
        positions[ids[i]].append(i)
    block = 1
    while (block + 1) * (block + 1) <= n:
        block += 1
    nb = (n + block - 1) // block
    block_best = [-1] * (nb * nb)
    for i in range(nb):
        freq = [0] * m
        cur, cur_freq = -1, 0
        for j in range(i, nb):
            start = j * block
            end = min(start + block, n)
            for p in range(start, end):
                id_ = ids[p]
                freq[id_] += 1
                if freq[id_] > cur_freq or (
                        freq[id_] == cur_freq
                        and id_ < cur):
                    cur, cur_freq = id_, freq[id_]
            block_best[i * nb + j] = cur
    seen = [0] * m
    mark = 0
    out = []
    for l, r, threshold in queries:
        mark += 1
        cand = []
        bl, br = l // block, r // block
        if bl == br:
            spans = [(l, r + 1)]
        else:
            spans = [(l, (bl + 1) * block),
                     (br * block, r + 1)]
        for a, b in spans:
            for p in range(a, b):
                id_ = ids[p]
                if seen[id_] != mark:
                    seen[id_] = mark
                    cand.append(id_)
        if br - bl >= 2:
            mid = block_best[(bl + 1) * nb
                             + (br - 1)]
            if seen[mid] != mark:
                seen[mid] = mark
                cand.append(mid)
        best_id, best_freq = -1, 0
        for id_ in cand:
            freq = majority_count(
                positions, id_, l, r)
            if freq > best_freq or (
                    freq == best_freq
                    and freq > 0
                    and id_ < best_id):
                best_id, best_freq = id_, freq
        if best_freq >= threshold and best_id >= 0:
            out.append(values[best_id])
        else:
            out.append(-1)
    return out



# ---- test harness
# ------------------------ The first
# two cases are the examples in the
# README: [1, 1, 2, 2, 1, 1] answering
# 1, -1, 2 and [3, 2, 3, 2, 3, 2, 3]
# answering 3, 2, 3, 2. Then extras: a
# single element; a tie broken to the
# smallest value, with the threshold
# above and at the tied frequency; all
# distinct; all the same; the value
# ceiling 1000000000 tying with 1; a
# threshold equal to the length with
# and without a unanimous subarray; a
# mode that changes between subranges;
# a descending-frequency array; the
# global mode excluded by the range,
# and a range whose mode is not the
# global one; a twenty-element pattern
# spanning several blocks; an empty
# nums, outside the constraints,
# answering -1; and an empty queries
# list answering nothing. Answers are
# printed flattened, space-separated,
# on the first line. Then a big case
# folding the 125 constructed cases
# with x, y and z each in 0..4 (eight
# values built from x, y, z modulo 3
# and 2, four fixed queries with
# thresholds from x and y). And 1000
# random cases from the LCG (seed
# 3636): n uniform in 1..12, values
# uniform in 1..4, then 1..6 queries,
# each drawing l uniform in 0..n-1, r
# uniform in l..n-1 and threshold
# uniform in 1..r-l+1. Every checksum
# folds an answer as check = (check *
# 131 + got + 1) % 1000000007, the +1
# keeping -1 answers nonnegative.


def fold(check, got):
    return (check * 131 + got + 1) % 1000000007


def fold_all(check, ans):
    for a in ans:
        check = fold(check, a)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def random_case(rng):
    n = 1 + rng.next() % 12
    nums = [1 + rng.next() % 4
            for _ in range(n)]
    q = 1 + rng.next() % 6
    queries = []
    for _ in range(q):
        l = rng.next() % n
        r = l + rng.next() % (n - l)
        t = 1 + rng.next() % (r - l + 1)
        queries.append([l, r, t])
    return nums, queries


def constructed_case(x, y, z):
    nums = [1 + x % 3, 1 + y % 3, 1 + z % 3,
            1 + (x + y) % 3, 1 + (y + z) % 3,
            1 + (x + z) % 3, 1 + x % 2,
            1 + y % 2]
    queries = [[0, 7, 1 + x % 3],
               [0, 3, 1 + y % 2], [2, 7, 2],
               [4, 4, 1]]
    return nums, queries


def main():
    cases = [
        ([1, 1, 2, 2, 1, 1],
         [[0, 5, 4], [0, 3, 3], [2, 3, 2]]),
        ([3, 2, 3, 2, 3, 2, 3],
         [[0, 6, 4], [1, 5, 2], [2, 4, 1],
          [3, 3, 1]]),
        ([5], [[0, 0, 1]]),
        ([2, 1, 2, 1],
         [[0, 3, 2], [0, 3, 3], [0, 3, 1]]),
        ([9, 7, 8], [[0, 2, 1], [0, 2, 2]]),
        ([4, 4, 4, 4], [[0, 3, 4], [1, 2, 2]]),
        ([1000000000, 1, 1000000000, 1,
          1000000000],
         [[0, 4, 3], [0, 3, 2], [1, 4, 2]]),
        ([1, 2, 1], [[0, 2, 3], [0, 2, 2]]),
        ([3, 1, 2, 3, 1, 3],
         [[0, 5, 3], [0, 4, 2], [2, 5, 2],
          [0, 2, 1]]),
        ([5, 5, 5, 4, 4, 3],
         [[0, 5, 3], [3, 5, 2], [0, 5, 4]]),
        ([1, 1, 1, 2, 2, 3, 3, 3],
         [[3, 4, 2], [5, 7, 3], [0, 7, 3],
          [2, 5, 2]]),
        ([2, 2, 1, 1, 1, 2, 3, 3, 3, 3,
          1, 1, 2, 2, 2, 3, 1, 3, 3, 2],
         [[0, 19, 6], [0, 19, 7], [4, 15, 4],
          [10, 19, 4], [0, 9, 4]]),
        ([], [[0, 0, 1]]),
        ([1, 2], []),
    ]
    shown = []
    for nums, queries in cases:
        for a in subarray_majority(nums, queries):
            shown.append(str(a))
    print(" ".join(shown))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                nums, queries = \
                    constructed_case(x, y, z)
                big = fold_all(
                    big,
                    subarray_majority(nums,
                                      queries))
    print(f"big case: checksum {big}")
    rng = Lcg(3636)
    check = 0
    for _case in range(1000):
        nums, queries = random_case(rng)
        check = fold_all(
            check, subarray_majority(nums, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
