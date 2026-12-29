#!/usr/bin/env python3
# Bench for LeetCode #3636: the star
# arm on one array of n = 4000 values
# uniform in 1..32 and 20000 queries,
# generated in the loop from the LCG
# seeded 3636 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw
# = state / 65536. The 4000 values are
# drawn first, then each query draws l
# uniform in 0..1999, a length offset
# uniform in 0..999 giving r = l + 1000
# + offset (lengths 1001..2000, r <=
# 3998), and a threshold uniform in
# 1..64, in that order. Generation is
# inside the timed region for every
# implementation. The sink folds every
# answer as check = (check * 131 + got +
# 1) % 1000000007 and prints "20000
# cases: checksum N".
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




class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3636)
    nums = [1 + rng.next() % 32
            for _ in range(4000)]
    queries = []
    for _q in range(20000):
        l = rng.next() % 2000
        r = l + 1000 + rng.next() % 1000
        t = 1 + rng.next() % 64
        queries.append([l, r, t])
    ans = subarray_majority(nums, queries)
    check = 0
    for a in ans:
        check = (check * 131 + a + 1) % 1000000007
    print(f"20000 cases: checksum {check}")


if __name__ == "__main__":
    main()
